# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 Michele Salerno e i contributori di EduWISP
"""Il vicepreside vede e può fare ciò che fa il dirigente; un docente no."""

import pytest
from django.contrib.auth import get_user_model
from eduwisp_users.models import Membership, Organization, Role
from rest_framework.test import APIClient

from eduwisp_api.models import AppToken

pytestmark = pytest.mark.django_db


def io(nome, scuola, **campi):
    utente = get_user_model().objects.create_user(nome)
    Membership.objects.create(user=utente, organization=scuola, **campi)
    api = APIClient()
    api.credentials(HTTP_AUTHORIZATION="Bearer " + AppToken.issue(utente, "prova")[1])
    risposta = api.get("/api/app/v1/io")
    assert risposta.status_code == 200, risposta.content
    return risposta.json()


def test_stesso_menu_del_dirigente():
    scuola = Organization.objects.create(name="Scuola fittizia", slug="fittizia")
    dirigente = io("preside", scuola, role=Role.SCHOOL_ADMIN)
    vice = io("vice", scuola, role=Role.SCHOOL_ADMIN, is_deputy=True)
    docente = io("prof", scuola, role=Role.TEACHER)
    assert vice["menu"] == dirigente["menu"]
    assert vice["ruoli"][0]["nome"] == "Vicepreside"
    assert dirigente["ruoli"][0]["nome"] == "Dirigente"
    voci = {v["id"] for v in docente["menu"]}
    assert not voci & {"istituto", "coordinamento"}
