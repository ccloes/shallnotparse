# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Docker and Compose."""
from shallnotparse.execution import Language

DOCKER = Language(__name__, "Docker", tools="")

DOCKER.setting("docker-build", "build", "Dockerfile *.Dockerfile Containerfile", "Runs in a container while the image is built", r"^[ \t]{0,20}RUN[ \t]{1,5}([^\n]{1,300})", boxed=True)
DOCKER.setting("docker-compose", "run", "compose.yaml compose.yml docker-compose.yml docker-compose.yaml",
               "Compose starts this program on your machine, or gives a container wide access to it",
               r"^[ \t]{1,20}(provider:[ \t]{0,5}\n[^\n]{0,300}|privileged:[ \t]{0,5}true|-[ \t]{1,5}[\"']?/var/run/docker\.sock[^\n]{0,100}|(?:pid|network_mode):[ \t]{0,5}[\"']?host)")
