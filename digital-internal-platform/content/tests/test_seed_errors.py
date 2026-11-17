import pytest
from django.core.management import CommandError, call_command
from wagtail.models import Site

from content.management.commands.seed_pages import Command


def test_fails_without_default_site(db):
    Site.objects.all().delete()

    with pytest.raises(CommandError, match="No default site found"):
        call_command("seed_pages", verbosity=0)


def test_unknown_link_slug_is_rejected():
    with pytest.raises(CommandError, match="unknown page 'missing'"):
        Command().resolve_links("See [[missing|a page]].", {})
