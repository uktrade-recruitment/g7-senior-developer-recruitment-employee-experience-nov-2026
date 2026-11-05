from django.core.management.base import BaseCommand

from people.models import Person, Team

TEAMS = ["Digital", "HR", "Finance", "Estates", "Digital "]

PEOPLE = [
    ("Ada", "Okafor", "Head of Digital", "London", "Digital"),
    ("Ben", "Hughes", "Senior Developer", "london", "Digital"),
    ("Chloe", "Patel", "HR Business Partner", "Darlington", "HR"),
    ("Dev", "Sharma", "Finance Analyst", "Glasgow", "Finance"),
    ("Erin", "Walsh", "Facilities Manager", "LDN", "Estates"),
    ("Ben", "Hughes", "Delivery Manager", "Darlington", "Digital "),
]


class Command(BaseCommand):
    help = "Seed people. Safe to run more than once."

    def handle(self, *args, **options):
        teams = {}
        for name in TEAMS:
            teams[name] = Team.objects.create(name=name)

        for first, last, title, location, team in PEOPLE:
            person = Person.objects.create(
                first_name=first,
                last_name=last,
                job_title=title,
                location=location,
                email=f"{first.lower()}.{last.lower()}@example.org",
                bio=f"<p>Hi, I'm {first}!</p>",
            )
            person.teams.add(teams[team])
