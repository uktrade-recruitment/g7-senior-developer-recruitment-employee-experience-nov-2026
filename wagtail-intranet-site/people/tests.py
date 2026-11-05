from unittest.mock import patch

import pytest
from django.core.management import call_command

from people.models import Person
from people.utils import slugify_name


def test_person_str():
    person = Person(first_name="Test", last_name="User")
    assert str(person) == f"{person.first_name} {person.last_name}"


def test_slugify_name():
    assert slugify_name("a", "b")


def test_slugify_name_handles_apostrophes():
    assert slugify_name("Mary Jane", "O'Neil") == "mary-jane-oneil"


@pytest.mark.django_db
def test_seed_people_is_idempotent():
    call_command("seed_people")
    call_command("seed_people")
    assert Person.objects.count() == 6


@patch("people.views.search_people", return_value=[])
@pytest.mark.django_db
def test_people_list_view(mock_search, client):
    response = client.get("/people/")
    assert response.status_code == 200
    mock_search.assert_called()
