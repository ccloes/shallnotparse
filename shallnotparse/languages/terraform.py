# Copyright 2026 Chad Cloes
# SPDX-License-Identifier: Apache-2.0
"""Terraform and OpenTofu."""
from shallnotparse.execution import Language

TERRAFORM = Language(__name__, "Terraform and OpenTofu")

TERRAFORM.setting("terraform", "run", "*.tf", "Terraform runs a program with this, in `plan` already if it is `external`",
                  r"(\bdata[ \t]{1,5}\"external\"[^\n]{0,200}|\bprovisioner[ \t]{1,5}\"local-exec\"[^\n]{0,200})", "terraform plan")
