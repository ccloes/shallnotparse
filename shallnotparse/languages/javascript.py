# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""JavaScript and TypeScript: npm, pnpm, Yarn, Bun, and settings files that are programs."""
from shallnotparse.execution import KEY, QUOTE, Language
from shallnotparse.util import as_dict, as_list

JAVASCRIPT = Language(__name__, "JavaScript and TypeScript", short="JavaScript", code=".js .mjs .cjs .jsx .ts .mts .cts .tsx .vue .svelte",
                      tools="node nodejs npm npx pnpm pnpx yarn bun bunx deno corepack",
                      calls=r"(?<![\w.])(?:(?:child_process|cp|childprocess)\.)?(?:exec|execsync|spawn|spawnsync|execfile|execfilesync|execa|execasync)\(" + QUOTE,
                      loads=r"\b(?:require|dlopen|process\.dlopen)\([^\n]{0,80}?[\"'`]([^\"'`\n]{1,120}\.(?:node|so|dll|dylib))[\"'`]")
AT_INSTALL = ("preinstall", "install", "postinstall", "prepare")

JAVASCRIPT.from_check("npm-root-scripts", "install", "install-script")


@JAVASCRIPT.json_commands("install", "package.json")
def install_scripts(config):
    scripts = as_dict(config.get("scripts"))
    return [scripts[key] for key in AT_INSTALL if scripts.get(key)]


@JAVASCRIPT.json_setting("npm-dependency-scripts", "install", "package.json", "The repo allows the install scripts of these packages")
def allowed_packages(config):
    found = as_list(config.get("trustedDependencies")) + [name for name, on in as_dict(config.get("allowScripts")).items() if on]
    found += [name for name, more in as_dict(config.get("dependenciesMeta")).items() if as_dict(more).get("built")]
    return [str(name) for name in found]


JAVASCRIPT.setting("npm-dependency-scripts", "install", "pnpm-workspace.yaml", "The repo allows the install scripts of these packages",
                   r"^(?:allowBuilds|onlyBuiltDependencies):[ \t]{0,5}\n((?:[ \t-][^\n]{0,200}\n?){1,20})")
JAVASCRIPT.program("binding-gyp", "install", "binding.gyp", "npm builds it, with commands that it may hold")
JAVASCRIPT.program("npm-extension", "any", ".npm-extension.mjs .npm-extension.cjs", "npm loads it", "npm ls")
JAVASCRIPT.program("pnpmfile", "any", ".pnpmfile.cjs .pnpmfile.mjs", "pnpm loads it, also with `--ignore-scripts`", "pnpm list")
JAVASCRIPT.setting("npmrc", "install", ".npmrc", "npm starts this program",
                   KEY + r"((?:git|script-shell|node-gyp|node-options|shell)[\"']?[ \t]{0,5}=[^\n]{1,300})", "npm install --ignore-scripts",
                   warn=("high", r"^(?:git|script-shell|node-gyp|shell)[\"']?[ \t]{0,5}=[ \t]{0,5}[\"']?\.{1,2}/|^node-options[^\n]{0,200}(?:--require|--import|-r)[ =]",
                         "starts a program from the repo in place of a tool"))
JAVASCRIPT.setting("yarn-path", "any", ".yarnrc.yml", "Yarn runs this file in place of itself", KEY + r"yarnPath[\"']?[ \t]{0,5}:[ \t]{0,5}([^\n#]{1,300})", "yarn --version", True)
JAVASCRIPT.setting("yarn-path", "any", ".yarnrc.yml", "Yarn loads these plugins", r"^[\"']?plugins[\"']?:[ \t]{0,5}\n((?:[ \t-][^\n]{0,300}\n?){1,6})", "yarn --version", True)
JAVASCRIPT.setting("yarn-path", "any", ".yarnrc", "Yarn runs this file in place of itself", r"^[ \t]{0,20}[\"']?yarn-path[\"']?[ \t]{1,5}([^\n]{1,300})", "yarn --version", True)
JAVASCRIPT.setting("corepack", "any", ".corepack.env", "Corepack gets the package manager from any web address that `packageManager` names, and runs it",
                   r"(COREPACK_ENABLE_UNSAFE_CUSTOM_URLS[ \t]{0,5}=[ \t]{0,5}[\"']?[1t][^\n]{0,20})", "corepack yarn --version",
                   warn=("high", r".", "lets the repo name any web address for the package manager"))
JAVASCRIPT.program("js-config", "build", "vite.config.* webpack.config.* rollup.config.* next.config.* babel.config.js babel.config.cjs "
                   "postcss.config.* gulpfile.* gruntfile.*", "The build tool runs it")
JAVASCRIPT.program("js-config", "build", "eslint.config.* .eslintrc.js .eslintrc.cjs .prettierrc.js .prettierrc.cjs prettier.config.*",
                   "The linter or formatter runs it, and so can your editor", "eslint --print-config a.js")
JAVASCRIPT.program("js-config", "test", "vitest.config.* jest.config.* playwright.config.* cypress.config.* karma.conf.js",
                   "The test tool runs it", "jest --showConfig")
JAVASCRIPT.setting("bun-preload", "test", "bunfig.toml", "Bun runs this before the program or the tests", KEY + r"preload[\"']?[ \t]{0,5}=[ \t]{0,5}([^\n]{1,300})", program=True)
JAVASCRIPT.leave_out("npx-local", "node_modules is scanned only with --include-deps")
JAVASCRIPT.leave_out("pnpm-run-installs", "what it runs are the install scripts, which have a line")

JAVASCRIPT.hands_off("build_tools", "install", "binding.gyp", r"\bsources\b", "Builds its C or C++ part with node-gyp")
JAVASCRIPT.hands_off("rust", "build", "package.json", r"\"(?:@napi-rs/cli|neon-cli|@neon-rs/cli|cargo-cp-artifact|wasm-pack)\"", "Builds its Rust part")
JAVASCRIPT.usually_calls("binding.gyp", "python")
