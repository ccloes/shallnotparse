# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Editors, dev containers and shells: what runs when you open the folder."""
from shallnotparse.execution import Language

EDITORS = Language(__name__, "Editors and shells")
INSIDE = ("onCreateCommand", "updateContentCommand", "postCreateCommand", "postStartCommand", "postAttachCommand")

EDITORS.from_check("vscode-tasks", "open", "editor-autorun", "VS Code runs this task, once you trust the folder")
EDITORS.from_check("devcontainer-initialize", "open", "devcontainer-host", "Runs on your machine before the dev container starts")
EDITORS.from_check("direnv", "open", "direnv", "direnv runs it, once you allow it")


@EDITORS.json_setting("devcontainer-inside", "open", "devcontainer.json .devcontainer.json", "Runs inside the dev container", boxed=True)
def devcontainer_inside(config):
    return [config[key] for key in INSIDE if config.get(key)]


EDITORS.setting("mise", "open", "mise.toml .mise.toml mise/config.toml .config/mise.toml", "mise runs it once you trust the file, also after later changes",
                r"^[ \t]{0,20}((?:_\.source|enter|cd|leave|preinstall|postinstall)[ \t]{0,5}=[^\n]{1,300}|[^\n]{0,200}\{\{[^\n}]{0,100}exec\([^\n]{0,200})")
EDITORS.setting("emacs-dir-locals", "open", ".dir-locals.el .dir-locals-2.el", "Emacs asks before it runs this", r"(\(eval[ \t\n]{1,20}\.[^\n]{0,200})")
EDITORS.program("vim-exrc", "open", ".vimrc .exrc .nvim.lua .nvimrc", "Vim or Neovim runs it, but only if you have switched `exrc` on")
EDITORS.program("gdb-init", "run", ".gdbinit", "GDB runs it, but only if your settings allow the folder")
EDITORS.leave_out("vscode-extensions", "they run the build files, which have a line of their own")
EDITORS.leave_out("jetbrains-open", "it runs the build files, which have a line of their own, and JetBrains doesn't name the file of its startup tasks")
EDITORS.leave_out("visual-studio-open", "it runs the project files, which have a line of their own")
EDITORS.leave_out("vim-modeline", "it sets options and runs nothing")
