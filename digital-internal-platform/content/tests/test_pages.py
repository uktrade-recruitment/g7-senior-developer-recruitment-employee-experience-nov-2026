import pytest
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.core.management import CommandError, call_command

from content.models import ContentPage, SectionPage
from content.seed_data import SECTIONS

EXPECTED_SECTIONS = len(SECTIONS)
EXPECTED_CONTENT_PAGES = sum(len(section["pages"]) for section in SECTIONS)


@pytest.fixture
def seeded(db):
    call_command("seed_pages", verbosity=0)


def get_html(client, url):
    response = client.get(url)
    assert response.status_code == 200
    return response.content.decode()


def test_creates_sections_and_pages(seeded):
    assert SectionPage.objects.count() == EXPECTED_SECTIONS
    assert ContentPage.objects.count() == EXPECTED_CONTENT_PAGES


def test_is_idempotent(seeded):
    call_command("seed_pages", verbosity=0)

    assert SectionPage.objects.count() == EXPECTED_SECTIONS
    assert ContentPage.objects.count() == EXPECTED_CONTENT_PAGES


def test_all_pages_are_live_and_render(seeded, client):
    pages = list(SectionPage.objects.all()) + list(ContentPage.objects.all())

    for page in pages:
        assert page.live, page.title
        html = get_html(client, page.url)
        assert f"<h1>{page.title}</h1>" in html, page.title


def test_home_page_lists_sections(seeded, client):
    html = get_html(client, "/")

    for section in SectionPage.objects.all():
        assert section.title in html


def test_internal_links_are_resolved(seeded, client):
    hybrid = ContentPage.objects.get(slug="hybrid-working")
    flexible = ContentPage.objects.get(slug="flexible-working")

    html = get_html(client, hybrid.url)

    assert f'href="{flexible.url}"' in html
    assert "[[" not in html


def test_description_is_searchable(seeded, client):
    home = SectionPage.objects.first().get_parent()
    page = ContentPage(
        title="Plain title",
        slug="plain-title",
        description="Contains the word zanzibarite only here.",
    )
    home.add_child(instance=page)

    response = client.get("/search/", {"query": "zanzibarite"})

    assert [result.pk for result in response.context["search_results"]] == [page.pk]


def test_breadcrumbs_show_ancestors(seeded, client):
    page = ContentPage.objects.get(slug="flexible-working")

    html = get_html(client, page.url)

    assert 'aria-label="Breadcrumbs"' in html
    assert page.get_parent().title in html


def test_on_this_page_links_to_heading_anchors(seeded, client):
    page = ContentPage.objects.get(slug="flexible-working")

    html = get_html(client, page.url)

    assert 'href="#how-to-make-a-request"' in html
    assert 'id="how-to-make-a-request"' in html


def test_tables_are_rendered(seeded, client):
    page = ContentPage.objects.get(slug="offices")

    html = get_html(client, page.url)

    assert "<table" in html
    assert "Riverside House" in html


def test_publishing_information_is_shown(seeded, client):
    page = ContentPage.objects.get(slug="hybrid-working")

    html = get_html(client, page.url)

    assert "Publishing information" in html
    assert page.contact_email in html
    assert "Clarified expectations for team days." in html


def test_dev_user_created_once(db, settings):
    settings.DEBUG = True
    call_command("seed_pages", "--create-dev-user", verbosity=0)
    call_command("seed_pages", "--create-dev-user", verbosity=0)

    users = get_user_model().objects.filter(username="admin")
    assert users.count() == 1
    assert users.get().is_superuser
    assert users.get().check_password("dev-password-123")


def test_dev_user_refused_when_debug_is_off(db, settings):
    settings.DEBUG = False

    with pytest.raises(CommandError):
        call_command("seed_pages", "--create-dev-user", verbosity=0)

    assert not get_user_model().objects.filter(username="admin").exists()


def test_no_dev_user_is_created_by_default(db):
    call_command("seed_pages", verbosity=0)

    assert not get_user_model().objects.filter(username="admin").exists()


def test_description_over_word_limit_is_invalid(db):
    page = ContentPage(
        title="Too long",
        slug="too-long",
        description=" ".join(["word"] * 31),
    )

    with pytest.raises(ValidationError) as excinfo:
        page.full_clean()

    assert "description" in excinfo.value.message_dict


def test_page_type_hierarchy(db):
    assert set(SectionPage.allowed_subpage_models()) == {SectionPage, ContentPage}
    assert set(ContentPage.allowed_subpage_models()) == {ContentPage}
