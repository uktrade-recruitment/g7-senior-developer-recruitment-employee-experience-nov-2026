import os
import re

import pytest
from django.core.management import call_command
from playwright.sync_api import Page, expect

# Playwright runs an event loop, which Django's async-safety check objects to.
os.environ.setdefault("DJANGO_ALLOW_ASYNC_UNSAFE", "true")

# serialized_rollback restores the home page and site created by migrations
# after each flush of the transactional database.
pytestmark = pytest.mark.django_db(transaction=True, serialized_rollback=True)


@pytest.fixture
def site(live_server) -> str:
    call_command("seed_pages", verbosity=0)
    return live_server.url


def test_home_page_lists_sections_and_navigates(page: Page, site: str):
    page.goto(site)

    expect(page.get_by_role("link", name="Working here").first).to_be_visible()
    page.get_by_role("link", name="Working here").first.click()

    expect(page).to_have_url(re.compile(r"/working-here/$"))
    expect(page.get_by_role("heading", level=1)).to_have_text("Working here")


def test_content_page_breadcrumbs_and_navigation(page: Page, site: str):
    page.goto(f"{site}/working-here/flexible-working/")

    breadcrumbs = page.get_by_role("navigation", name="Breadcrumbs")
    expect(breadcrumbs.get_by_role("link", name="Home")).to_be_visible()
    expect(breadcrumbs.get_by_role("listitem").last).to_have_text("Flexible working")

    breadcrumbs.get_by_role("link", name="Working here").click()
    expect(page).to_have_url(re.compile(r"/working-here/$"))


def test_on_this_page_link_jumps_to_heading(page: Page, site: str):
    page.goto(f"{site}/working-here/flexible-working/")

    nav = page.get_by_role("navigation", name="On this page")
    nav.get_by_role("link", name="How to make a request").click()

    expect(page).to_have_url(re.compile(r"#how-to-make-a-request$"))
    expect(
        page.get_by_role("heading", name="How to make a request", level=2)
    ).to_be_in_viewport()


def test_internal_link_in_body_works(page: Page, site: str):
    page.goto(f"{site}/working-here/flexible-working/")

    page.get_by_role("main").get_by_role("link", name="Hybrid working").click()

    expect(page.get_by_role("heading", level=1)).to_have_text("Hybrid working")


def test_publishing_information_expands(page: Page, site: str):
    page.goto(f"{site}/working-here/flexible-working/")

    summary = page.get_by_text("Publishing information")
    contact = page.get_by_role("link", name=re.compile(r"@"))
    expect(contact).to_be_hidden()

    summary.click()

    expect(contact).to_be_visible()


def test_search_finds_page(page: Page, site: str):
    page.goto(site)

    page.get_by_role("searchbox", name="Search the Digital Internal Platform").fill(
        "flexible"
    )
    page.get_by_role("button", name="Search").click()

    expect(page).to_have_url(re.compile(r"/search/\?query=flexible"))
    result = page.get_by_role("link", name="Flexible working")
    expect(result.first).to_be_visible()
    result.first.click()
    expect(page.get_by_role("heading", level=1)).to_have_text("Flexible working")


def test_search_with_no_results(page: Page, site: str):
    page.goto(f"{site}/search/?query=qqqzzzxxx")

    expect(page.get_by_text("No results found")).to_be_visible()


def test_missing_page_shows_404(page: Page, site: str):
    response = page.goto(f"{site}/does-not-exist/")

    assert response is not None
    assert response.status == 404
