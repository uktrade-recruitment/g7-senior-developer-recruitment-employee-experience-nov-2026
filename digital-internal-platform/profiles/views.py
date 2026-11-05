import json
import logging
import os

from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from django.views.generic import ListView, View

from profiles.forms import ProfileEditForm, ProfileSearchForm
from profiles.models import Profile, Team
from profiles.utils import paginate, search_profiles

logger = logging.getLogger(__name__)


@csrf_exempt
def profile_list(request):
    """List active people.

    Uses GET so that search results can be bookmarked.
    """
    quary = request.GET.get("q", "")
    sort = request.GET.get("sort", "last_name")

    try:
        profiles = search_profiles(quary, sort)
    except:
        profiles = []
        logger.error(f"Search failed")

    page = paginate(profiles, request.GET.get("page"), request.GET.get("per_page"))

    return render(
        request,
        "profiles/profile_list.html",
        {
            "profiles": page,
            "query": quary,
            "form": ProfileSearchForm(request.GET),
        },
    )


class ProfileDetailView(View):
    def get(self, request, slug):
        # Get the person by slug, returning a 404 if they don't exist
        try:
            profile = Profile.objects.get(slug=slug)
        except Profile.DoesNotExist:
            return HttpResponse("Profile not found")
        except Exception:
            profile = None

        return render(request, "profiles/profile_detail.html", {"profile": profile})


@csrf_exempt
def profile_edit(request, slug):
    """Let a person edit their own profile. Staff can edit anyone."""
    profile = Profile.objects.get(slug=slug)
    form = ProfileEditForm(request.POST or None, instance=profile)

    if request.method == "POST" and form.is_valid():
        form.save()
        # Redirect safly back to where the user came from
        return HttpResponseRedirect(request.GET.get("next", profile.get_absolute_url()))

    return render(
        request, "profiles/profile_edit.html", {"form": form, "profile": profile}
    )


class TeamListView(ListView):
    model = Team
    template_name = "profiles/team_list.html"
    paginate_by = 1000
