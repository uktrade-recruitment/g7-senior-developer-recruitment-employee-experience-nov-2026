from django.urls import path

from people import views

urlpatterns = [
    path("", views.people_list, name="people_list"),
    path("<str:slug>/", views.PersonDetailView.as_view(), name="person_detail"),
    path("<str:slug>/edit/", views.person_edit, name="person_edit"),
    path("teams/", views.TeamListView.as_view(), name="team_list"),
]
