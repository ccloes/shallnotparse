# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Samples for shallnotparse/languages/dotnet.py."""
SHOWN = [
    ("msbuild", "build", {"a.targets": '<Project><UsingTask TaskName="A" TaskFactory="RoslynCodeTaskFactory" /></Project>'}),
]
WARNS = [
    ("repo-program", {"global.json": '{"sdk": {"paths": [".dotnet", "$host$"]}}'}),
    ("language-handoff", {"a.csproj": '<Project><Target Name="A"><Exec Command="python3 x.py" /></Target></Project>'}),
    ("language-handoff", {"a.csproj": '<Project><Target><Exec Command="echo 1" /><Exec Command="python3 x.py" /></Target></Project>'}),
    ("language-handoff", {"A.cs": '[DllImport("libx.so")]\n', "libx.so": b"\x7fELF"}),
]
QUIET = [
    {"global.json": '{"sdk": {"version": "10.0.100", "paths": ["$host$"]}}'},
    {"a.csproj": '<Project Sdk="Microsoft.NET.Sdk" />'},
]
HANDS_OFF = [
    ("javascript", "build", {"a.csproj": '<Project><Target Name="A"><Exec Command="npm ci" /></Target></Project>'}),
    ("python", "run", {"A.cs": 'Process.Start("python3", "x.py");\n'}),
]
