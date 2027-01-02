# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Samples for shallnotparse/languages/java.py."""
SHOWN = [
    ("build-wrappers", "build", {"gradle/wrapper/gradle-wrapper.properties": "distributionUrl=https\\://services.gradle.org/distributions/gradle-9.0-bin.zip\n"}),
    ("maven-folder", "any", {".mvn/extensions.xml": "<extensions><extension><artifactId>x</artifactId></extension></extensions>"}),
]
WARNS = [
    ("repo-program", {"gradle.properties": "org.gradle.java.home=tools/jdk\n"}),
    ("repo-program", {"gradle.properties": "org.gradle.jvmargs=-Xmx1g -javaagent:tools/a.jar\n"}),
    ("repo-program", {"gradle.properties": "org.gradle.java.home: tools/jdk\r\n"}),
    ("repo-program", {".mvn/jvm.config": "-javaagent:tools/a.jar\n"}),
    ("build-download", {"build.gradle": "new URL(address).withInputStream { }\nfile.setExecutable(true)\n'./x'.execute()\n"}),
    ("language-handoff", {"build.gradle": "exec { commandLine 'python3', 'x.py' }\n"}),
    ("language-handoff", {"build.gradle": "System.load(\"$dir/libx.so\")\n", "libx.so": b"\x7fELF"}),
]
QUIET = [
    {"gradle.properties": "org.gradle.java.home =  /usr/lib/jvm/21\n"},
    {"gradle.properties": "org.gradle.java.home=/usr/lib/jvm/21\norg.gradle.jvmargs=-Xmx1g\n"},
    {".mvn/jvm.config": "-Xmx1g\n"},
    {"build.gradle": "plugins { id 'java' }\nexec { commandLine 'java', '-version' }\n"},
]
HANDS_OFF = [
    ("build_tools", "build", {"app/build.gradle": "android { externalNativeBuild { cmake { } } }\n"}),
    ("javascript", "build", {"build.gradle.kts": 'plugins { id("com.github.node-gradle.node") }\n'}),
    ("javascript", "build", {"pom.xml": "<plugin><artifactId>frontend-maven-plugin</artifactId></plugin>"}),
    ("javascript", "build", {"build.gradle": "exec { commandLine 'npm', 'ci' }\n"}),
]
