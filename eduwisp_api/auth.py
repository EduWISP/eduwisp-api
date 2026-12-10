# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 Michele Salerno e i contributori di EduWISP
"""Compatibilità: l'autenticazione a token è passata al modulo di base (ADR-0031)."""

from eduwisp_users.auth import (  # noqa: F401
    AppTokenAuthentication,
    SolaLettura,
    is_read_only_account,
)
