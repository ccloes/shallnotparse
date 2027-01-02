# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Java, Kotlin, Scala and Groovy: Gradle, Maven, sbt and Ant."""
from shallnotparse.execution import QUOTE, Language

JAVA = Language(__name__, "Java and other JVM languages", short="Java", code=".java .kt .kts .scala .groovy .gradle .clj",
                tools="java javac gradle gradlew mvn mvnw sbt ant kotlinc",
                calls=r"(?:\bcommandLine\b[ \t]{0,3}[=(]?|\bexecutable\b[ \t]{0,3}[=(]?|\bProcessBuilder\(|\.exec\()" + QUOTE,
                loads=r"\bSystem\.load\([^\n]{0,80}?\"([^\"\n]{1,120}\.(?:so|dll|dylib|jnilib))\"")
SWAPPED = "starts a program or an agent from the repo in place of plain Java"

JAVA.program("gradle-scripts", "build", "build.gradle build.gradle.kts settings.gradle settings.gradle.kts", "Gradle runs it before any task", "gradle help")
JAVA.setting("gradle-properties", "any", "gradle.properties", "Gradle starts Java with this",
             r"^[ \t]{0,20}(org\.gradle\.java\.home[ \t]{0,5}[=: \t][^\n]{1,300}|org\.gradle\.jvmargs[ \t]{0,5}[=: \t][^\n]{0,300}-(?:javaagent|agentpath|agentlib|XX:On)[^\n]{0,300})",
             "gradle help", warn=("high", r"java\.home(?:[ \t]{0,5}[=:]|[ \t])[ \t]{0,5}(?![/~=: \t]|[a-z]:)|-(?:javaagent|agentpath|XX:On)", SWAPPED))
JAVA.program("build-wrappers", "build", "gradlew mvnw", "The build tool's wrapper, which downloads the tool", "./gradlew --version")
JAVA.setting("build-wrappers", "build", "gradle-wrapper.properties maven-wrapper.properties", "The wrapper downloads and runs this",
             r"^[ \t]{0,20}distributionUrl[ \t]{0,5}[=: \t][ \t]{0,5}([^\n]{1,300})")
JAVA.setting("maven-plugins", "build", "pom.xml", "Maven runs commands or scripts with this plugin",
             r"<artifactId>((?:exec-maven|maven-antrun|gmaven|gmavenplus|groovy-maven|maven-scripting|frontend-maven|download-maven)[\w-]{0,30})</artifactId>", "mvn validate")
JAVA.setting("maven-folder", "any", ".mvn/jvm.config", "Maven starts Java with this", r"(-(?:javaagent|agentpath|agentlib|XX:On\w{1,30}=)[^\n]{0,300})", "mvn --version", True,
             warn=("high", r".", SWAPPED))
JAVA.setting("maven-folder", "any", ".mvn/extensions.xml", "Maven downloads and loads this extension", r"<artifactId>([^<\n]{1,200})")
JAVA.program("sbt-ant", "build", "build.sbt project/*.sbt build.xml", "sbt or Ant runs it")
JAVA.leave_out("annotation-processors", "they come in compiled jars of dependencies")

JAVA.hands_off("build_tools", "build", "build.gradle build.gradle.kts", r"\bexternalNativeBuild\b", "Builds its C or C++ part")
JAVA.hands_off("javascript", "build", "pom.xml", r"<artifactId>frontend-maven-plugin", "Builds its JavaScript part")
JAVA.hands_off("javascript", "build", "build.gradle build.gradle.kts", r"com\.github\.node-gradle\.node|com\.moowork\.node", "Builds its JavaScript part")
JAVA.usually_calls("*.gradle", "javascript")
JAVA.usually_calls("*.gradle.kts", "javascript")
