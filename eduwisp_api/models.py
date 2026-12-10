# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 Michele Salerno e i contributori di EduWISP
"""Compatibilità: AppToken è passato al modulo di base (eduwisp-users, ADR-0031).

Resta questo rimando perché serviva sia alla scuola sia alla famiglia; importarlo
da qui continua a funzionare.
"""

from eduwisp_users.models import AppToken  # noqa: F401
