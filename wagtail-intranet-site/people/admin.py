from django.contrib import admin

from people.models import Person, Team

admin.site.register(Person)
admin.site.register(Team)
