# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Python: pip, uv, Poetry, PDM, Hatch, pytest, tox and friends."""
from shallnotparse.execution import KEY, QUOTE, Language

PYTHON = Language(__name__, "Python", code=".py .pyi .pyx", tools="python python2 python3 py pip pip3 pipx uv uvx poetry pytest tox",
                  calls=r"\b(?:subprocess\.\w{1,20}|os\.(?:system|popen|exec\w{1,3}|spawn\w{1,4})|check_call|check_output|popen|self\.spawn)\(" + QUOTE,
                  loads=r"\b(?:CDLL|WinDLL|PyDLL|LoadLibrary|dlopen|load_library)\([^\n]{0,120}?[\"']([^\"'\n]{1,120}\.(?:so|dll|dylib)[\d.]{0,8})[\"']")

# Python runs these files of a folder in place of its own module with that name
MODULES = ("argparse ast base64 codecs collections configparser copy csv ctypes datetime email enum functools getpass glob hashlib http "
           "importlib inspect io json logging math os pathlib pickle platform random re shutil signal site socket ssl string struct "
           "subprocess sys tempfile threading time token tokenize traceback types typing unittest urllib uuid warnings zipfile")

PYTHON.program("python-build", "install", "setup.py", "pip and uv run it, also when they only download or plan", "pip install --dry-run .")
PYTHON.setting("python-build", "install", "pyproject.toml", "pip and uv run a build program that lies in the repo",
               KEY + r"(backend-path[\"']?[ \t]{0,5}=[^\n]{1,300})", program=True)
PYTHON.program("uv-project", "install", "hatch_build.py pdm_build.py", "Runs when the project is built, which `uv run` does first", "uv run true")
PYTHON.setting("uv-project", "install", "pyproject.toml", "Poetry or PDM runs it",
               r"^\[tool\.(?:pdm\.scripts|poetry\.build)\][ \t]{0,5}\n([^\[\n][^\n]{0,300})")
PYTHON.from_check("python-pth", "any", "python-pth", "Runs each time Python starts, if it lies in an environment")
PYTHON.program("python-path", "any", " ".join("/%s.py" % name for name in MODULES.split()),
               "Python takes it for its own module of that name when it runs in this folder", "python3 -c 'import json'")
PYTHON.program("pytest", "test", "conftest.py", "pytest runs it", "pytest --collect-only")
PYTHON.program("python-runners", "test", "toxfile.py noxfile.py", "tox or Nox runs it", "nox --list")
PYTHON.setting("python-runners", "test", "tox.ini", "tox runs these commands", r"^commands(?:_pre)?[ \t]{0,5}=[ \t]{0,5}\n?[ \t]{0,20}([^\n]{1,300})")
PYTHON.program("python-runners", "build", "conf.py", "Sphinx runs it")
PYTHON.program("python-runners", "run", "/tasks.py", "Invoke runs it, if you use Invoke", "invoke --list")
PYTHON.setting("python-linters", "any", "mypy.ini .mypy.ini setup.cfg pyproject.toml .pylintrc pylintrc .flake8 tox.ini",
               "The linter or type checker runs it",
               r"^[ \t]{0,20}(init[-_]hook[ \t]{0,5}=[^\n]{1,300}|plugins[ \t]{0,5}=[^\n]{0,200}\.py\b[^\n]{0,100}|\[flake8:local-plugins\])", "mypy a.py")
PYTHON.leave_out("jupyter", "opening a notebook runs nothing")

PYTHON.hands_off("rust", "install", "pyproject.toml", r"[\"'](?:maturin|setuptools[-_]rust)\b", "Builds its Rust part")
PYTHON.hands_off("build_tools", "install", "pyproject.toml", r"[\"'](?:scikit-build(?:-core)?|meson-python|mesonpy|cffi|cython|pybind11|nanobind)\b", "Builds its C or C++ part")
PYTHON.hands_off("build_tools", "install", "setup.py", r"\b(?:ext_modules|cffi_modules)[ \t]{0,5}=", "Builds its C or C++ part")
