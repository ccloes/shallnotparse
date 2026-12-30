# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Run every reviewer over every request, side by side, without passing the spending limit."""
import threading
import time
from concurrent.futures import ThreadPoolExecutor

from . import clean
from .prompt import SCHEMA, SYSTEM, BadReply, parse
from .transport import CallError

PER_REVIEWER = 3   # requests at the same time to one provider
TRIES = 3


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

    def __init__(self, reviewer, requests):
        self.reviewer = reviewer
        self.requests = requests
        self.read = []       # parts it confirmed reading
        self.findings = []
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


def worst_cost(reviewer, request):
    # Our token count is a guess, and random-looking text can hold twice as many.
    return reviewer.cost(request.tokens * 2, reviewer.max_output)


def likely_cost(reviewer, request):
    """For the "about" figure only. Thinking counts as output and grows with the input."""
    return reviewer.cost(request.tokens, 1_000 + request.tokens // 10)


def run(repo_requests, reviewers, budget, settings, progress=lambda text: None, sleep=time.sleep):
    """repo_requests holds one list of requests per repo. Returns one list of Reviews per repo."""
    reviews = [[Review(reviewer, requests) for reviewer in reviewers] for requests in repo_requests]
    lock = threading.Lock()
    stopped = {}  # reviewer label: why none of its other requests can work
    cancelled = threading.Event()  # Ctrl+C: send nothing more

    def one(review, request):
        label = review.reviewer.label
        if label in stopped:
            return note(review, stopped[label])
        for attempt in range(1, TRIES + 1):
            if cancelled.is_set():
                return note(review, "stopped by you")
            message, codes = request.build()
            held = worst_cost(review.reviewer, request)
            if not budget.reserve(held):
                return note(review, "spending limit reached, so not everything was sent (--max-usd)")
            cost, wait, again = held, 0, False  # if anything unforeseen happens, count the most
            try:
                reply = review.reviewer.call(SYSTEM, message, SCHEMA)
                if reply.input_tokens is not None and reply.output_tokens is not None:
                    cost = review.reviewer.cost(reply.input_tokens, reply.output_tokens)
                with lock:
                    review.models.add(clean(reply.model, 80))
                    review.tokens[0] += reply.input_tokens or 0
                    review.tokens[1] += reply.output_tokens or 0
                read, findings, verdict = parse(reply.text, request, codes)
                with lock:
                    review.read += [request.parts[file_id] for file_id in read]
                    review.findings += findings
                    review.verdicts.append(verdict)
                    if len(read) < len(request.parts):
                        review.errors.append("did not confirm reading %d of %d files" % (
                            len(request.parts) - len(read), len(request.parts)))
                return None
            except BadReply as err:
                problem, again = "unusable reply: %s" % err, attempt < 2
            except CallError as err:
                problem = clean(settings.scrub(str(err)), 300)
                if err.status == 404:
                    problem += " | To use another model, set %s_MODEL in .env" % review.reviewer.name.upper()
                cost = held if err.billed else 0.0
                again, wait = err.retry and attempt < TRIES, err.wait or 2 ** attempt
                if err.fatal:
                    stopped[label] = problem
            except Exception as err:  # an adapter tripped over an odd answer
                problem = "unexpected answer from the provider (%s)" % type(err).__name__
            finally:
                budget.settle(held, cost)
                with lock:
                    review.cost += cost
            if not again:
                return note(review, problem)
            sleep(wait)
        return None

    def note(review, problem):
        with lock:
            if problem not in review.errors:
                review.errors.append(problem)

    def work(review, request, repo_number):
        one(review, request)
        progress("repo %d: %s has done a request" % (repo_number + 1, review.reviewer.label))

    # The first request of each repo holds the files that steer agents, so those go first.
    jobs = [(index, number, slot, request) for number, requests in enumerate(repo_requests)
            for index, request in enumerate(requests) for slot in range(len(reviewers))]
    jobs.sort(key=lambda job: job[:3])
    pools = [ThreadPoolExecutor(PER_REVIEWER) for _ in reviewers]
    try:
        waiting = [pools[slot].submit(work, reviews[number][slot], request, number)
                   for _, number, slot, request in jobs]
        for future in waiting:
            future.result()
    except BaseException:
        cancelled.set()
        raise
    finally:
        for pool in pools:
            pool.shutdown(wait=False, cancel_futures=True)
    return reviews
