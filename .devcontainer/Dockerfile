# syntax is left out on purpose: that line would download another image to run the build
# Two images: the proxy, and the tools that everything else runs in. Base images are pinned
# by digest (each covers Intel and Arm); Dependabot proposes newer ones.

FROM alpine:3.23@sha256:469c9ea410b9215eaee7976ba6c0639039b444be8e5d638f7abbada189971eb2 AS proxy
# Squid needs a certificate to read the name in a TLS greeting, and shows it when it refuses one.
RUN apk add --no-cache openssl squid \
 && openssl req -x509 -newkey rsa:2048 -nodes -days 3650 -subj "/CN=not allowed by the sandbox" \
      -keyout /etc/squid/refusal.pem -out /tmp/cert.pem 2>/dev/null \
 && cat /tmp/cert.pem >> /etc/squid/refusal.pem && rm /tmp/cert.pem \
 && chown squid:squid /etc/squid/refusal.pem && chmod 400 /etc/squid/refusal.pem
COPY .devcontainer/squid.conf /etc/squid/squid.conf
USER squid
CMD ["squid", "-N", "-f", "/etc/squid/squid.conf"]

FROM astral/uv:0.13.12@sha256:9a080616fc96583cc7014041433121eec66b0e00d255a25b4d9ba81397716fbb AS uv

FROM python:3.15-slim-trixie@sha256:0f67aa500f18586fe4e9bb124c4431661e28e5254fddab76027fc8b8fc751b8a AS tools
RUN apt-get update \
 && apt-get install --yes --no-install-recommends git \
 && rm -rf /var/lib/apt/lists/* \
 && useradd --create-home --uid 1000 dev \
 && install --directory --owner=dev --group=dev /workspace /home/dev/.claude
# The packages of uv.lock, checked against its hashes. --no-build takes only ready-made
# packages, so no package can run code here.
COPY pyproject.toml uv.lock /tmp/project/
RUN --mount=from=uv,source=/uv,target=/usr/local/bin/uv \
    UV_PROJECT_ENVIRONMENT=/opt/venv UV_LINK_MODE=copy UV_PYTHON_DOWNLOADS=never \
    uv sync --project /tmp/project --locked --extra aws --no-install-project --no-build --no-cache \
 && rm -r /tmp/project
COPY .devcontainer/gitconfig /etc/gitconfig
COPY --chmod=755 .devcontainer/start.sh /usr/local/bin/sandbox-start
COPY --chmod=755 .devcontainer/check.py /usr/local/bin/sandbox-check
ENV PATH=/opt/venv/bin:/usr/local/bin:/usr/bin:/bin PYTHONDONTWRITEBYTECODE=1 RUFF_NO_CACHE=true
USER dev
WORKDIR /workspace
CMD ["sleep", "infinity"]

# Only for "sandbox claude". The checksums are of the packages that npm serves for this version.
FROM scratch AS claude-amd64
ADD --checksum=sha256:aa6c5fe617c96991641336efaa28c37f302a8cd4ea30b7b2c1fae20c0932b2b6 \
    https://registry.npmjs.org/@anthropic-ai/claude-code-linux-x64/-/claude-code-linux-x64-2.1.352.tgz /claude.tgz
FROM scratch AS claude-arm64
ADD --checksum=sha256:34f415063aba3eb8e8289d446cb1ceac4dc07021a9c81ee54d3e8d488e900b31 \
    https://registry.npmjs.org/@anthropic-ai/claude-code-linux-arm64/-/claude-code-linux-arm64-2.1.352.tgz /claude.tgz
ARG TARGETARCH
FROM claude-${TARGETARCH} AS claude-package

FROM tools AS claude
USER root
RUN --mount=from=claude-package,source=/claude.tgz,target=/tmp/claude.tgz \
    tar --extract --gzip --file /tmp/claude.tgz --directory /usr/local/bin --strip-components=1 --no-same-owner package/claude
USER dev
