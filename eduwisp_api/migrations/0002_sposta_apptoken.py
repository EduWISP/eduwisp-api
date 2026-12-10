# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 Michele Salerno e i contributori di EduWISP
"""AppToken passa al modulo di base eduwisp-users (ADR-0031).

Qui si rimuove solo dallo stato ORM di eduwisp_api: la tabella fisica
«eduwisp_api_apptoken» resta, ora gestita da eduwisp_users (migrazione 0005).
Nessun dato viene toccato.
"""

from django.db import migrations


class Migration(migrations.Migration):
    dependencies = [
        ("eduwisp_api", "0001_initial"),
        ("eduwisp_users", "0005_apptoken"),
    ]

    operations = [
        migrations.SeparateDatabaseAndState(
            state_operations=[migrations.DeleteModel(name="AppToken")],
        ),
    ]
