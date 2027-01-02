# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""C#, F# and Visual Basic: MSBuild and the .NET SDK."""
from shallnotparse.execution import QUOTE, Language
from shallnotparse.util import as_dict, as_list

DOTNET = Language(__name__, ".NET", code=".cs .fs .vb .csproj .fsproj .vbproj .razor", tools="dotnet msbuild nuget",
                  calls=r"\b(?:Process\.Start|ProcessStartInfo)\(" + QUOTE,
                  loads=r"\b(?:DllImport|LibraryImport|NativeLibrary\.Load)\([^\n]{0,80}?\"([^\"\n]{1,120}\.(?:so|dll|dylib))\"")
PROJECTS = "*.csproj *.fsproj *.vbproj *.vcxproj *.proj *.targets *.props"

DOTNET.setting("msbuild", "install", PROJECTS, "MSBuild runs these targets first, whatever you asked for",
               r"\bInitialTargets[ \t]{0,5}=[ \t]{0,5}\"([^\"]{1,200})\"", "dotnet restore")
DOTNET.setting("msbuild", "build", PROJECTS, "MSBuild runs this command", r"<Exec\b[^>]{0,500}?\bCommand[ \t]{0,5}=[ \t]{0,5}\"([^\"]{1,400})")
DOTNET.setting("msbuild", "build", PROJECTS, "MSBuild compiles and runs code in this file", r"<UsingTask\b[^>]{0,500}?(\w{0,20}CodeTaskFactory)", program=True)
DOTNET.program("msbuild-folder", "build", "Directory.Build.props Directory.Build.targets Directory.Build.rsp Directory.Solution.targets",
               "MSBuild adds it to every project below it", "dotnet restore")


@DOTNET.json_setting("dotnet-sdk-path", "any", "global.json", ".NET looks for its SDK in these folders first", "dotnet --version",
                     warn=("medium", r"(?<!\$)\b(?!host\b)\w|\.", "takes the .NET SDK, a program, from a folder that the repo names"))
def sdk_paths(config):
    return [str(path) for path in as_list(as_dict(config.get("sdk")).get("paths")) if path != "$host$"]


DOTNET.usually_calls("*.csproj", "javascript")  # the templates for web projects
