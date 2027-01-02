# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Samples for shallnotparse/languages/javascript.py."""
SHOWN = [
    ("yarn-path", "any", {".yarnrc.yml": '\ufeff"yarnPath": .yarn/yarn.cjs\r\n'}),
    ("npm-dependency-scripts", "install", {"pnpm-workspace.yaml": "allowBuilds:\r\n  esbuild: true\r\n"}),
    ("yarn-path", "any", {".yarnrc": 'yarn-path ".yarn/yarn.js"\n'}),
    ("js-config", "build", {"vite.config.ts": "export default {}\n"}),
    ("js-config", "test", {"jest.config.js": "module.exports = {}\n"}),
]
WARNS = [
    ("repo-program", {".npmrc": "git=./tools/git\n"}),
    ("repo-program", {".npmrc": "node-options=--require ./x.js\n"}),
    ("repo-program", {".corepack.env": "COREPACK_ENABLE_UNSAFE_CUSTOM_URLS=1\n"}),
    ("build-download", {"package.json": '{"scripts": {"postinstall": "node ./scripts/get.js"}}',
                        "scripts/get.js": "await fetch(URL); fs.chmodSync(file, 0o755); child_process.spawnSync(file);"}),
    ("build-download", {"package.json": '{"scripts": {"install": "node get"}}', "get.js": "fetch(URL); fs.chmodSync(file, '755'); execFileSync(file);"}),
    ("build-download", {"package.json": '{"scripts": {"preinstall": "sh ./get.sh"}}', "get.sh": "curl -o tool $URL\nchmod +x tool && ./tool\n"}),
    ("language-handoff", {"package.json": '{"scripts": {"postinstall": "python3 setup_tools.py"}}'}),
    ("language-handoff", {"package.json": '{"scripts": {"install": "node x.js"}}', "x.js": "const {execSync} = require('child_process'); execSync('python3 y.py');"}),
    ("language-handoff", {"index.js": "require('./fast.node')", "fast.node": b"\x7fELF"}),
]
QUIET = [
    {".npmrc": "registry=https://registry.npmjs.org/\nnode-options=--max-old-space-size=4096\n"},
    {".corepack.env": "COREPACK_ENABLE_STRICT=0\n"},
    {"package.json": '{"scripts": {"test": "python3 x.py"}}'},
    {"scripts/get.js": "await fetch(URL); fs.chmodSync(file, 0o755); child_process.spawnSync(file);"},
    {"a.js": "/x/.exec('python3 x'); require('./fast.node')"},
]
HANDS_OFF = [
    ("build_tools", "install", {"binding.gyp": "{'targets': [{'sources': ['a.cc']}]}"}),
    ("rust", "build", {"package.json": '{"devDependencies": {"@napi-rs/cli": "3"}}'}),
    ("python", "run", {"a.js": "child_process.spawn('python3', ['x.py'])"}),
]
