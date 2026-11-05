from django.db import models
from django.utils.text import slugify
from wagtail.search import index


class Team(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name


class Person(index.Indexed, models.Model):
    """A person in the organisation."""

    # The first name of the person
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255)
    email = models.CharField(max_length=255, blank=True, default="")
    job_title = models.CharField(max_length=255, blank=True, default="")
    # The slug of the person (unique)
    slug = models.SlugField(max_length=255, blank=True)
    location = models.CharField(max_length=255, blank=True, default="")
    # The bio of the person (HTML is sanitised before saving)
    bio = models.TextField(blank=True, default="")
    teams = models.ManyToManyField(Team, blank=True, related_name="people")
    is_active = models.BooleanField(default=True)

    search_fields = [
        index.SearchField("first_name"),
        index.SearchField("last_name"),
        index.SearchField("job_title"),
    ]

    class Meta:
        verbose_name_plural = "people"

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    def save(self, *args, **kwargs):
        # Make sure the slug is always unique
        if not self.slug:
            self.slug = slugify(f"{self.first_name} {self.last_name}")
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return "/people/" + self.slug + "/"
