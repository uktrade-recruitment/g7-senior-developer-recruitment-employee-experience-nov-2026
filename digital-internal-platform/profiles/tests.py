from unittest.mock import patch

import pytest
from django.core.management import call_command

from profiles.models import Profile
from profiles.utils import slugify_name


def test_profile_str():
    profile = Profile(first_name="Test", last_name="User")
    assert str(profile) == f"{profile.first_name} {profile.last_name}"


def test_slugify_name():
    assert slugify_name("a", "b")


def test_slugify_name_handles_apostrophes():
    assert slugify_name("Mary Jane", "O'Neil") == "mary-jane-oneil"


@pytest.mark.django_db
def test_seed_profiles_is_idempotent():
    call_command("seed_profiles")
    call_command("seed_profiles")
    assert Profile.objects.count() == 6


@patch("profiles.views.search_profiles", return_value=[])
@pytest.mark.django_db
def test_profile_list_view(mock_search, client):
    response = client.get("/profiles/")
    assert response.status_code == 200
    mock_search.assert_called()
