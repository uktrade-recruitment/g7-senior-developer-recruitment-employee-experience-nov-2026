from wagtail.models import Page


class HomePage(Page):
    subpage_types = ["content.SectionPage", "content.ContentPage"]
