#!/bin/sh
# Runs inside the sandbox. On first use, clone the repo into the sandbox's own disk: the
# container never gets a folder of yours that it can write to.
set -eu
if [ ! -e /workspace/.git ]; then
    git clone --quiet --no-hardlinks /source/.git /workspace
fi
exec "$@"
