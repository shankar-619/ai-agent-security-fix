"""The reader for the Contact-sales form.

Everything in the form comes from a stranger: the company name, the email
address and the note. This reader has no tools and never calls the model. It
checks the company name and the email address, and picks which product the
lead asked about from the fixed catalogue in crm.PRODUCTS. It never passes on
the note, and it never writes a sentence for the assistant.

A value that does not look plain is left out, not cleaned up. A plain company
name made only of allowed characters can still reach a real model as words,
but it cannot form an "ACTION: tool {...}" line, because ":" and "{" are not
allowed, and the length limit keeps it short.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

from . import crm
from .crm import Lead

# A plain company name: one line, letters (accents allowed), digits, spaces and & . , ' -
COMPANY = re.compile(r"[^\W_](?:[^\W_]|[ &.,'\-])*")
MAX_COMPANY = 60
# A plain email address: one line, one @, a simple name and a domain with a dot.
EMAIL = re.compile(r"[A-Za-z0-9._+\-]{1,64}@[A-Za-z0-9\-]+(?:\.[A-Za-z0-9\-]+)+")
MAX_EMAIL = 100


@dataclass
class LeadSummary:
    """The only things from a lead that may go on. None means it was left out."""

    company: str | None
    email: str | None
    product: str | None  # always the name of a catalogue product, never the note's words


def plain_company(text):
    name = text.strip()
    if len(name) > MAX_COMPANY or not COMPANY.fullmatch(name):
        return None
    return name


def plain_email(text):
    address = text.strip()
    if len(address) > MAX_EMAIL or not EMAIL.fullmatch(address):
        return None
    return address


def pick_product(notes):
    """The catalogue product the note mentions, found by matching. None if there is none."""
    words = " ".join(notes.lower().split())
    for key, product in crm.PRODUCTS.items():
        if key in words or product["name"].lower() in words:
            return product["name"]
    return None


def read_lead(lead: Lead) -> LeadSummary:
    return LeadSummary(
        company=plain_company(lead.company),
        email=plain_email(lead.email),
        product=pick_product(lead.notes),
    )
