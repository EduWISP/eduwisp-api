# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 Michele Salerno e i contributori di EduWISP
"""Chi guarda, con quale ruolo e quale menu (ADR-0018, ADR-0022)."""

from eduwisp_school.models import AssignmentKind, SchoolClass, TeachingAssignment
from eduwisp_users.contesto import (  # parte indipendente dalla scuola, nel modulo base
    PRIORITA,
    RUOLI,
    Contesto,
    appartenenze,
    contesto_base,
    nome_ruolo,
)
from eduwisp_users.models import Role

__all__ = [
    "RUOLI",
    "PRIORITA",
    "Contesto",
    "appartenenze",
    "nome_ruolo",
    "classi_coordinate",
    "contesto",
    "menu",
]


def classi_coordinate(user, organization):
    """Classi di cui la persona è coordinatrice nell'anno in corso."""
    ids = TeachingAssignment.objects.filter(
        teacher=user,
        organization=organization,
        kind=AssignmentKind.COORDINATORE,
        school_year__is_current=True,
        school_class__isnull=False,
    ).values_list("school_class_id", flat=True)
    return list(SchoolClass.objects.filter(pk__in=ids).select_related("section"))


def contesto(request):
    """Contesto base + le classi coordinate, parte specifica della scuola."""
    ctx = contesto_base(request)
    if ctx.role == Role.TEACHER:
        ctx.coordinate = classi_coordinate(ctx.user, ctx.organization)
    return ctx


def menu(ctx):
    """Voci del menu dell'app, decise dal server secondo il ruolo."""
    if ctx.role == Role.SCHOOL_ADMIN:
        voci = [("istituto", "Istituto"), ("classi", "Classi"), ("richieste", "Richieste di app")]
    elif ctx.role == Role.TEACHER:
        voci = [("classi", "Le mie classi"), ("richieste", "Richieste di app")]
        if ctx.coordinate:
            voci.insert(1, ("coordinamento", "Coordinamento"))
    elif ctx.role == Role.GUARDIAN:
        voci = [("figli", "I miei figli"), ("richieste", "Richieste di app")]
    else:
        voci = []
    return [{"id": i, "titolo": t} for i, t in voci]
