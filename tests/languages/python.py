# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Samples for shallnotparse/languages/python.py."""
SHOWN = [
    ("python-build", "install", {"pyproject.toml": '[build-system]\nrequires = []\nbackend-path = ["tools"]\n'}),
    ("uv-project", "install", {"hatch_build.py": "print(1)\n"}),
    ("uv-project", "install", {"pyproject.toml": "[tool.pdm.scripts]\npost_install = \"python x.py\"\n"}),
    ("python-runners", "test", {"noxfile.py": "print(1)\n"}),
    ("python-runners", "test", {"tox.ini": "[testenv]\ncommands =\n    python x.py\n"}),
]
WARNS = [
    ("build-download", {"setup.py": "import subprocess, os\nurlretrieve(URL, 'x')\nos.chmod('x', 0o755)\nsubprocess.run(['./x'])\n"}),
    ("language-handoff", {"setup.py": "import subprocess\nsubprocess.check_call(['node', 'build.js'])\n"}),
    ("language-handoff", {"conftest.py": "os.system('cargo run')\n"}),
    ("language-handoff", {"app.py": "import ctypes\nctypes.CDLL(os.path.join(HERE, 'libfast.so'))\n", "lib/libfast.so": b"\x7fELF"}),
]
QUIET = [
    {"app.py": "import ctypes\nctypes.CDLL('libc.so.6')\n"},
    {"setup.py": "from setuptools import setup\nsetup(ext_modules=[])\n"},
    {"tests/json.py": "x = 1\n"},
    {"app.py": "check_output(node, 1)\nrun(['node'])\nurlretrieve(URL)\nos.chmod('x', 0o755)\nsubprocess.run(['./x'])\n"},
]
HANDS_OFF = [
    ("rust", "install", {"pyproject.toml": '[build-system]\nrequires = ["maturin>=1"]\n', "a.py": "a = 1\n"}),
    ("build_tools", "install", {"pyproject.toml": '[build-system]\nrequires = ["meson-python"]\n'}),
    ("build_tools", "install", {"setup.py": "setup(ext_modules=[Extension('a', ['a.c'])])\n"}),
    ("javascript", "run", {"app.py": "subprocess.run(['/usr/bin/node', 'x.js'])\n"}),
]
