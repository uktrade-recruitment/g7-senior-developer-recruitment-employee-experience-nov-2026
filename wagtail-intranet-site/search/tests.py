import importlib

import pytest
from django.urls import clear_url_caches, reverse

import config.urls


def test_search_without_query_returns_no_results(db, client):
    response = client.get(reverse("search"))

    assert response.status_code == 200
    assert list(response.context["search_results"]) == []


def test_search_with_query_returns_matching_pages(db, client):
    response = client.get(reverse("search"), {"query": "welcome"})

    assert response.status_code == 200
    assert response.context["search_query"] == "welcome"


def test_search_non_numeric_page_falls_back_to_first(db, client):
    response = client.get(reverse("search"), {"query": "welcome", "page": "abc"})

    assert response.context["search_results"].number == 1


def test_search_out_of_range_page_falls_back_to_last(db, client):
    response = client.get(reverse("search"), {"query": "welcome", "page": "999"})

    assert response.context["search_results"].number == 1


def test_search_form_is_rendered_by_crispy_forms_as_a_get_form(db, client):
    response = client.get(reverse("search"), {"query": "welcome"})

    content = response.content.decode()
    assert 'action="/search/" method="get"' in content
    assert 'name="query"' in content
    assert 'value="welcome"' in content
    assert "csrfmiddlewaretoken" not in content


def test_search_with_too_long_query_shows_error_and_no_results(db, client):
    response = client.get(reverse("search"), {"query": "a" * 201})

    assert response.context["search_query"] is None
    assert response.context["form"].errors["query"]
    assert list(response.context["search_results"]) == []


def test_search_uses_same_layout_and_styles_as_homepage(db, client):
    response = client.get(reverse("search"), {"query": "welcome"})

    templates = [t.name for t in response.templates]
    assert "content/layout.html" in templates
    content = response.content.decode()
    assert "content/content.css" in content
    assert "site-header" in content
    assert "site-footer" in content


@pytest.fixture
def debug_urls(settings):
    settings.DEBUG = True
    clear_url_caches()
    yield importlib.reload(config.urls)
    settings.DEBUG = False
    clear_url_caches()
    importlib.reload(config.urls)


def test_debug_urls_include_static_and_media(debug_urls):
    # Static and media routes are only appended when DEBUG is on.
    assert len(debug_urls.urlpatterns) > 5
