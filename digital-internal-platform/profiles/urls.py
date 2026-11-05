from django.urls import path

from profiles import views

urlpatterns = [
    path("", views.profile_list, name="profile_list"),
    path("<str:slug>/", views.ProfileDetailView.as_view(), name="profile_detail"),
    path("<str:slug>/edit/", views.profile_edit, name="profile_edit"),
    path("teams/", views.TeamListView.as_view(), name="team_list"),
]
