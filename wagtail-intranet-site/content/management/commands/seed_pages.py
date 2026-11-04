import re

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from wagtail.models import Page, Site

from content.models import ContentPage, SectionPage
from content.seed_data import SECTIONS


LINK_PATTERN = re.compile(r"\[\[([\w-]+)\|([^\]]+)\]\]")

BLOCK_TYPES = {
    "h2": "heading2",
    "h3": "heading3",
    "text": "text_section",
}


class Command(BaseCommand):
    help = (
        "Create the example sections and pages under the home page. "
        "Safe to run more than once: existing pages are updated, not duplicated."
    )

    @transaction.atomic
    def handle(self, *args, **options):
        home = self.get_home_page()

        # Pass 1: create every page so that links between pages can be resolved.
        pages_by_slug: dict[str, Page] = {}
        content_specs: list[tuple[ContentPage, dict]] = []

        for section_spec in SECTIONS:
            section = self.get_or_create_section(home, section_spec)
            pages_by_slug[section_spec["slug"]] = section

            for page_spec in section_spec["pages"]:
                page = self.get_or_create_content_page(section, page_spec)
                pages_by_slug[page_spec["slug"]] = page
                content_specs.append((page, page_spec))

        # Pass 2: fill in the bodies, now that every link target exists.
        for page, spec in content_specs:
            page.description = spec["description"]
            page.contact_email = spec.get("contact_email", "")
            page.body = self.build_body(spec["body"], pages_by_slug)
            page.page_updates = [
                {"type": "page_update", "value": update}
                for update in spec.get("updates", [])
            ]
            page.save_revision().publish()

        self.stdout.write(
            self.style.SUCCESS(
                f"Seeded {len(SECTIONS)} sections and {len(content_specs)} pages "
                f"under '{home.title}'."
            )
        )

    def get_home_page(self) -> Page:
        try:
            return Site.objects.get(is_default_site=True).root_page
        except Site.DoesNotExist as error:
            raise CommandError(
                "No default site found. Run `python manage.py migrate` first."
            ) from error

    def get_or_create_section(self, parent: Page, spec: dict) -> SectionPage:
        section = SectionPage.objects.child_of(parent).filter(slug=spec["slug"]).first()
        if section is None:
            section = parent.add_child(
                instance=SectionPage(title=spec["title"], slug=spec["slug"])
            )
        section.title = spec["title"]
        section.intro = spec["intro"]
        section.save_revision().publish()
        return section

    def get_or_create_content_page(self, parent: Page, spec: dict) -> ContentPage:
        page = ContentPage.objects.child_of(parent).filter(slug=spec["slug"]).first()
        if page is None:
            page = parent.add_child(
                instance=ContentPage(title=spec["title"], slug=spec["slug"])
            )
        page.title = spec["title"]
        return page

    def build_body(self, parts: list[tuple], pages_by_slug: dict[str, Page]) -> list:
        stream_data = []
        for kind, value in parts:
            if kind == "table":
                stream_data.append(
                    {
                        "type": "data_table",
                        "value": {
                            "data": value,
                            "first_row_is_table_header": True,
                            "first_col_is_header": False,
                            "table_caption": "",
                        },
                    }
                )
            elif kind == "text":
                stream_data.append(
                    {
                        "type": BLOCK_TYPES[kind],
                        "value": self.resolve_links(value, pages_by_slug),
                    }
                )
            else:
                stream_data.append({"type": BLOCK_TYPES[kind], "value": value})
        return stream_data

    def resolve_links(self, html: str, pages_by_slug: dict[str, Page]) -> str:
        def replace(match: re.Match) -> str:
            slug, text = match.groups()
            try:
                target = pages_by_slug[slug]
            except KeyError as error:
                raise CommandError(
                    f"Seed data links to unknown page '{slug}'."
                ) from error
            return f'<a linktype="page" id="{target.pk}">{text}</a>'

        return LINK_PATTERN.sub(replace, html)
