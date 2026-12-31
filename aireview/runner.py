# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Run every reviewer over every request, side by side, without passing the spending limit."""
import signal
import threading
import time
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait

from . import SEVERITIES, clean
from .prompt import BadReply, Request
from .transport import CallError

PER_REVIEWER = 3   # requests at the same time to one provider
TRIES = 3
QUIET = 15         # seconds without news before a sign of life
GLANCE = 0.2       # seconds between looks for a Ctrl+C


class Budget:
    """Before a request is sent, its highest possible cost is set aside. After it, only what
    it really cost is kept. If the outcome is unknown, such as a timeout, all of it is."""

    def __init__(self, limit):
        self.limit, self.spent, self.held, self.running = limit, 0.0, 0.0, 0
        self.change = threading.Condition()

    def reserve(self, amount):
        with self.change:
            while self.spent + self.held + amount > self.limit:
                if not self.running:
                    return False
                self.change.wait()  # a request that is under way may turn out cheaper
            self.held += amount
            self.running += 1
            return True

    def settle(self, held, cost):
        with self.change:
            self.held -= held
            self.running -= 1
            self.spent += cost
            self.change.notify_all()


class Review:
    """What one reviewer made of one repo."""
    otherwise = "name only the others in AI_REVIEW_REVIEWERS in .env"  # how to do without it

    def __init__(self, reviewer, requests):
        self.reviewer = reviewer
        self.requests = requests
        self.read = []       # parts it confirmed reading
        self.findings = []
        self.answers = {}    # number in Repo.leads: (answer, why)
        self.verdicts = []   # its own word for each request
        self.errors = []
        self.models = set()  # models that really answered
        self.cost = 0.0
        self.tokens = [0, 0]  # in and out, as the provider counted them

    @property
    def status(self):
        total = sum(len(r.parts) for r in self.requests)
        if total and len(self.read) == total:
            return "complete"
        return "partial" if self.read else "failed"

    def add(self, reply, request, again):
        """Keep what a reply says. `again`: these files went out before, so a problem that is
        already listed for the same line counts once, with the worse of the two severities."""
        before = list(self.findings) if again else []
        for finding in reply.findings:
            twin = next((f for f in before if all(f[k] == finding[k] for k in ("file", "line", "category"))), None)
            if twin is None:
                self.findings.append(finding)
            elif SEVERITIES.index(finding["severity"]) > SEVERITIES.index(twin["severity"]):
                self.findings[self.findings.index(twin)] = finding
                before.remove(twin)
        self.read += [request.parts[file_id] for file_id in reply.read]
        self.verdicts.append(reply.verdict)
        for number, answer in reply.answers.items():
            if self.answers.get(number, answer)[0] == answer[0] or answer[0] == "problem":
                self.answers[number] = answer  # a "problem" is never taken back


def worst_cost(reviewer, request):
    # Our token count is a guess, and random-looking text can hold twice as many.
    return reviewer.cost(request.tokens * 2, reviewer.max_output)


def likely_cost(reviewer, request):
    """For the "about" figure only. Thinking counts as output and grows with the input."""
    return reviewer.cost(request.tokens, 1_000 + request.tokens // 10 + 80 * len(request.leads))


def catch_ctrl_c():
    """Returns a list that gets an entry when Ctrl+C is pressed, and a function that ends this.

    By default, Python raises KeyboardInterrupt in the middle of whatever runs. Inside its own
    thread code, that can turn into another error, after which it waits for every answer."""
    pressed = []
    if (threading.current_thread() is not threading.main_thread()
            or signal.getsignal(signal.SIGINT) is not signal.default_int_handler):  # such as ignored, with nohup
        return pressed, lambda: None
    signal.signal(signal.SIGINT, lambda *_: pressed.append(True))
    return pressed, lambda: signal.signal(signal.SIGINT, signal.default_int_handler)


def run(repo_requests, reviewers, budget, settings, progress=lambda text: None, sleep=None, kind=Review):
    """repo_requests holds one list of requests per repo. Returns one list of Reviews per repo."""
    reviews = [[kind(reviewer, requests) for reviewer in reviewers] for requests in repo_requests]
    lock = threading.Lock()
    stopped = {}  # reviewer label: why none of its other requests can work
    pressed, let_go = catch_ctrl_c()
    cancelled = threading.Event()  # ends the waits before another try
    sleep = sleep or cancelled.wait
    active = {}   # request under way: (reviewer, when it went out), for the sign of life

    def over():
        """Send nothing more."""
        return bool(pressed) or cancelled.is_set()

    def one(review, request, name, resend=False):
        """Send a request, again if that can help. Returns the problem if it failed, and the
        parts that a good reply did not confirm."""
        label = review.reviewer.label
        for attempt in range(1, TRIES + 1):
            if label in stopped:
                return note(review, stopped[label]), []
            if over():
                return note(review, "stopped by you"), []
            message, codes = request.build()
            held = worst_cost(review.reviewer, request)
            if not budget.reserve(held):
                return note(review, "spending limit reached, so not everything was sent (--max-usd)"), []
            if over():  # it may have waited for its share of the budget
                budget.settle(held, 0.0)
                return note(review, "stopped by you"), []
            cost, pause, again = held, 0, False  # if anything unforeseen happens, count the most
            with lock:
                active[name] = label, time.monotonic()
            try:
                reply = review.reviewer.call(request.system, message, request.schema)
                if reply.input_tokens is not None and reply.output_tokens is not None:
                    cost = review.reviewer.cost(reply.input_tokens, reply.output_tokens)
                with lock:
                    review.models.add(clean(reply.model, 80))
                    review.tokens[0] += reply.input_tokens or 0
                    review.tokens[1] += reply.output_tokens or 0
                parsed = request.parse(reply.text, codes)
                with lock:
                    review.add(parsed, request, resend)
                return None, [part for file_id, part in request.parts.items() if file_id not in parsed.read]
            except BadReply as err:
                problem, again = "unusable reply: %s" % err, attempt < 2
            except CallError as err:
                problem = clean(settings.scrub(str(err)), 300)
                if err.lasting:
                    problem += (" | Trying again now won't help. Turn on billing or raise the limit at %s, or leave %s "
                                "out: %s") % (review.reviewer.company, review.reviewer.name, review.otherwise)
                elif err.status == 404:
                    problem += " | To use another model, set %s_MODEL in .env" % review.reviewer.name.upper()
                cost = held if err.billed else 0.0
                again, pause = err.retry and attempt < TRIES, err.wait or 2 ** attempt
                if err.fatal:
                    stopped[label] = problem
            except Exception as err:  # an adapter tripped over an odd answer
                problem = "unexpected answer from the provider (%s)" % type(err).__name__
            finally:
                budget.settle(held, cost)
                with lock:
                    review.cost += cost
                    active.pop(name, None)
            if not again:
                return note(review, problem), []
            progress("%s: %s. Trying again %s (try %d of %d)" % (
                name, problem, "in %d s" % pause if pause else "now", attempt + 1, TRIES))
            sleep(pause)
        return None, []

    def note(review, problem):
        with lock:
            if problem not in review.errors:
                review.errors.append(problem)
        return problem

    def work(review, request, number, index):
        if over():
            return
        label = review.reviewer.label
        name = label if len(jobs) == len(reviewers) else "%s, repo %d, request %d of %d" % (
            label, number + 1, index + 1, len(repo_requests[number]))
        known = label in stopped
        problem, unread = one(review, request, name)
        if unread:
            missed = "did not confirm reading %d of %d files"
            progress("%s: %s. Sending %s once more" % (
                name, missed % (len(unread), len(request.parts)), "it" if len(unread) == 1 else "them"))
            problem, still = one(review, Request(unread, request.all_leads), name, resend=True)
            if problem:  # the reason is noted already
                note(review, missed % (len(unread), len(request.parts)))
            elif still:
                note(review, missed % (len(still), len(request.parts)) + ", also when sent again")
        if not known and not over():
            progress("%s: %s" % (name, "gave up: " + problem if problem else "answered"))

    def still_waiting():
        now = time.monotonic()
        with lock:
            rows = sorted((now - since, label) for label, since in active.values())
        if rows:
            labels = list(dict.fromkeys(label for _, label in rows))
            progress("Still waiting for %s (%d s so far)" % (", ".join(labels), rows[-1][0]))

    # The first request of each repo holds the files that steer agents, so those go first.
    jobs = [(index, number, slot, request) for number, requests in enumerate(repo_requests)
            for index, request in enumerate(requests) for slot in range(len(reviewers))]
    jobs.sort(key=lambda job: job[:3])
    pools = [ThreadPoolExecutor(PER_REVIEWER) for _ in reviewers]
    try:
        if jobs:
            progress("Sending %d request%s to %s" % (
                len(jobs), "" if len(jobs) == 1 else "s", ", ".join(r.label for r in reviewers)))
        pending = {pools[slot].submit(work, reviews[number][slot], request, number, index)
                   for index, number, slot, request in jobs}
        heard = time.monotonic()
        while pending:
            # A short wait, because a Ctrl+C just before it starts, or one that the system hands
            # to another thread, does not end it.
            done, pending = wait(pending, timeout=min(GLANCE, QUIET), return_when=FIRST_COMPLETED)
            if pressed:
                raise KeyboardInterrupt
            for future in done:
                future.result()
            if done:
                heard = time.monotonic()
            elif time.monotonic() - heard >= QUIET:
                still_waiting()
                heard = time.monotonic()
    except BaseException:
        cancelled.set()
        raise
    finally:
        while pools:  # gone before let_go(), because Python drops an error that comes up as they go
            pools.pop().shutdown(wait=False, cancel_futures=True)
        let_go()
    if pressed:  # after the last look
        raise KeyboardInterrupt
    return reviews
