import pytest
from home.models import HomePage

from wagtail.models import Page, Site


@pytest.fixture
def homepage(db):
    root_page = Page.get_first_root_node()
    Site.objects.create(hostname="testsite", root_page=root_page, is_default_site=True)
    homepage = HomePage(title="Home")
    root_page.add_child(instance=homepage)
    return homepage


def test_root_create(db):
    assert Page.objects.get(pk=1) is not None


def test_homepage_create(db):
    root_page = Page.objects.get(pk=1)
    root_page.add_child(instance=HomePage(title="Home"))
    assert HomePage.objects.filter(title="Home").exists()


def test_homepage_is_renderable(homepage, client):
    response = client.get(homepage.url)
    assert response.status_code == 200


def test_homepage_template_used(homepage, client):
    response = client.get(homepage.url)
    assert "home/home_page.html" in [t.name for t in response.templates]
