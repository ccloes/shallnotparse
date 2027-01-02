# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Samples for shallnotparse/languages/rust.py."""
SHOWN = [
    ("cargo-build-script", "build", {"Cargo.toml": '[package]\nbuild = "build/main.rs"\n'}),
]
WARNS = [
    ("repo-program", {".cargo/config.toml": '[build]\nrustc-wrapper = "./tools/wrap"\n'}),
    ("repo-program", {".cargo/config.toml": 'build = { "rustc-wrapper" = "./tools/wrap" }\r\n'}),
    ("repo-program", {".cargo/config.toml": '"build".\'rustc-wrapper\' = "./tools/wrap"\n'}),
    ("repo-program", {".cargo/config.toml": '[target.x]\nlinker = "clang"\n[build]\nrustc-wrapper = "./tools/wrap"\n'}),
    ("repo-program", {"rust-toolchain.toml": '[toolchain]\npath = "tools/rust"\n'}),
    ("build-download", {"build.rs": 'fn main() { reqwest::get(URL); set_mode(0o755); Command::new("./tool"); }'}),
    ("build-download", {"Cargo.toml": 'build = "b/x.rs"\n', "b/x.rs": 'fn main() { ureq::get(URL); set_mode(0o755); Command::new("./tool"); }'}),
    ("language-handoff", {"build.rs": 'fn main() { Command::new("node").arg("x.js"); }'}),
    ("language-handoff", {"build.rs": 'fn main() { ' + 'Command::new("make");\n' * 9 + 'Command::new("node"); }'}),
    ("language-handoff", {"build.rs": 'fn main() { Library::new("lib/libx.so"); }', "lib/libx.so": b"\x7fELF"}),
]
QUIET = [
    {".cargo/config.toml": '[build]\nrustc-wrapper = "sccache"\n'},
    {"rust-toolchain.toml": '[toolchain]\nchannel = "1.90"\n'},
    {"src/main.rs": 'fn main() { reqwest::get(URL); set_mode(0o755); Command::new("./tool"); }'},  # it runs only when you start it
    {"build.rs": 'fn main() { Command::new("rustc").arg("--version"); Command::new("git"); }'},
]
HANDS_OFF = [
    ("build_tools", "build", {"build.rs": "fn main() { cc::Build::new().file(\"a.c\").compile(\"a\"); }"}),
    ("build_tools", "build", {"build.rs": 'fn main() { Command::new("make"); }'}),
    ("python", "run", {"src/main.rs": 'fn main() { Command::new("python3").arg("x.py"); }'}),
]
