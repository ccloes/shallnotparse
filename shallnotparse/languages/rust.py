# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Rust: Cargo and its settings."""
from shallnotparse.execution import KEY, QUOTE, Language

RUST = Language(__name__, "Rust", code=".rs", tools="cargo rustc rustup", calls=r"\bCommand::new\(" + QUOTE,
                loads=r"\bLibrary::new\([^\n]{0,80}?\"([^\"\n]{1,120}\.(?:so|dll|dylib))\"")

RUST.program("cargo-build-script", "build", "build.rs", "Cargo compiles and runs it, also when it only checks the code", "cargo check")
RUST.setting("cargo-build-script", "build", "Cargo.toml", "Cargo compiles and runs this file, also when it only checks the code",
             KEY + r"build[\"']?[ \t]{0,5}=[ \t]{0,5}[\"'](?!build\.rs[\"'])([^\"'\n]{1,300})", "cargo check", True)
RUST.setting("cargo-proc-macro", "build", "Cargo.toml", "Runs inside the compiler", r"^[ \t]{0,20}(proc[-_]macro[ \t]{0,5}=[ \t]{0,5}true)", "cargo check", True)
RUST.setting("cargo-config", "any", ".cargo/config.toml .cargo/config", "Cargo starts this program",
             KEY + r"((?:build[\"']?\.[\"']?)?(?:rustc|rustc-wrapper|rustc-workspace-wrapper|rustdoc|linker|runner|credential-provider|global-credential-providers)[\"']?[ \t]{0,5}=[^\n]{1,300})",
             "cargo tree", warn=("medium", r"^(?:build[\"']?\.[\"']?)?(?:rustc|rustdoc|credential|global)[\w-]{0,30}[\"']?[ \t]{0,5}=[ \t]{0,5}\[?[ \t]{0,5}[\"'][^\"'\n]{0,200}/",
                                 "starts a program from the repo in place of a tool"))
RUST.setting("rust-toolchain", "any", "rust-toolchain.toml rust-toolchain", "Cargo and rustc are taken from this folder",
             KEY + r"(path[\"']?[ \t]{0,5}=[^\n]{1,300})", "cargo --version", True,
             warn=("medium", r".", "takes Cargo and the compiler from a folder that the repo names"))

RUST.hands_off("build_tools", "build", "*.rs", r"\b(?:cc::Build|cmake::(?:Config|build)|autotools::|cxx_build::|bindgen::)", "Builds or binds its C or C++ part")
