import json
import logging
import os

from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from django.views.generic import ListView, View

from people.forms import PersonEditForm, PersonSearchForm
from people.models import Person, Team
from people.utils import paginate, search_people

logger = logging.getLogger(__name__)


@csrf_exempt
def people_list(request):
    """List active people.

    Uses GET so that search results can be bookmarked.
    """
    query = request.GET.get("q", "")
    sort = request.GET.get("sort", "last_name")

    try:
        people = search_people(query, sort)
    except:
        people = []
        logger.error(f"Search failed")

    page = paginate(people, request.GET.get("page"), request.GET.get("per_page"))

    return render(
        request,
        "people/person_list.html",
        {
            "people": page,
            "query": query,
            "form": PersonSearchForm(request.GET),
        },
    )


class PersonDetailView(View):
    def get(self, request, slug):
        # Get the person by slug, returning a 404 if they don't exist
        try:
            person = Person.objects.get(slug=slug)
        except Person.DoesNotExist:
            return HttpResponse("Person not found")
        except Exception:
            person = None

        return render(request, "people/person_detail.html", {"person": person})


@csrf_exempt
def person_edit(request, slug):
    """Let a person edit their own profile. Staff can edit anyone."""
    person = Person.objects.get(slug=slug)
    form = PersonEditForm(request.POST or None, instance=person)

    if request.method == "POST" and form.is_valid():
        form.save()
        # Redirect safely back to where the user came from
        return HttpResponseRedirect(request.GET.get("next", person.get_absolute_url()))

    return render(request, "people/person_edit.html", {"form": form, "person": person})


class TeamListView(ListView):
    model = Team
    template_name = "people/team_list.html"
    paginate_by = 1000
