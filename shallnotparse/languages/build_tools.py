# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""C and C++, and build tools for any language: Make, CMake, Autotools, Meson, Ninja, Bazel, just, Task, SCons and Conan."""
from shallnotparse.execution import Language

BUILD = Language(__name__, "C, C++ and general build tools", short="C or C++", code=".c .h .cc .cpp .cxx .hh .hpp",
                 tools="make gmake cmake ninja meson gcc g++ cc c++ clang clang++ bazel scons conan autoconf autoreconf", calls_all=True)
MAKEFILES = "Makefile GNUmakefile *.mk"

BUILD.program("make", "build", MAKEFILES, "Make runs it")
BUILD.setting("make", "build", MAKEFILES, "Make runs this as it reads the file", r"(\$\(shell[ \t][^\n]{1,300}|^[\w.-]{1,60}[ \t]{0,5}!=[^\n]{1,300})", "make -n")
BUILD.program("cmake", "build", "CMakeLists.txt", "CMake runs it before the build")
BUILD.setting("cmake", "build", "CMakeLists.txt *.cmake", "CMake runs this command before the build", r"(\bexecute_process[ \t\n]{0,20}\([^)]{1,300})")
BUILD.program("autotools-meson-ninja", "build", "configure configure.ac autogen.sh bootstrap build.ninja", "The first step of the build", "./configure --help")
BUILD.setting("autotools-meson-ninja", "build", "meson.build", "Meson runs this command before the build", r"(\brun_command[ \t]{0,5}\([^)]{1,300})")
BUILD.program("bazel", "any", "tools/bazel", "Bazelisk runs this in place of Bazel", "bazel version")
BUILD.setting("bazel", "any", ".bazelrc", "Bazel starts this program", r"(--(?:workspace_status_command|run_under|server_javabase|host_jvm_args)[= ][^\n]{1,300})")
BUILD.setting("bazel", "build", "MODULE.bazel WORKSPACE WORKSPACE.bazel *.bzl", "Bazel runs this before the build",
              r"(\b(?:repository_ctx|rctx|ctx|module_ctx|mctx)\.execute[ \t]{0,5}\([^)]{1,200})")
BUILD.program("task-runners", "run", "justfile .justfile Taskfile.yml Taskfile.yaml", "Every recipe also runs the commands that the file's values come from", "task --dry a")
BUILD.program("scons-conan", "build", "SConstruct SConscript", "SCons runs it", "scons -n")
BUILD.program("scons-conan", "install", "conanfile.py", "Conan runs it", "conan inspect .")
