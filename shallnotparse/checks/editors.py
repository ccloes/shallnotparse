# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Things that run when a folder is opened in an editor, a dev container or a shell."""
import json
import re

from shallnotparse.api import as_dict, as_list, json_check, text_check


@json_check(".vscode/tasks.json")
def vscode_tasks(file, config):
    for task in as_list(config.get("tasks")):
        task = as_dict(task)
        if as_dict(task.get("runOptions")).get("runOn") == "folderOpen":
            yield file.flag("high", "editor-autorun", "Task runs when the folder is opened", task.get("command", ""))


@json_check("devcontainer.json", ".devcontainer.json")
def devcontainer(file, config):
    if config.get("initializeCommand"):
        yield file.flag("high", "devcontainer-host", "initializeCommand runs on your machine, not in the container",
                        json.dumps(config["initializeCommand"]))
    for mount in as_list(config.get("mounts")):
        if re.search(r"docker\.sock|\.ssh|\.aws|localEnv:HOME", json.dumps(mount)):
            yield file.flag("high", "devcontainer-mount", "Mounts sensitive host paths", json.dumps(mount))


@text_check(".envrc")
def direnv(file):
    yield file.flag("medium", "direnv", "direnv script, runs on cd once allowed")
