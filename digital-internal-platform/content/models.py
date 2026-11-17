from django.core.exceptions import ValidationError
from django.db import models
from wagtail.admin.panels import FieldPanel, MultiFieldPanel
from wagtail.fields import StreamField
from wagtail.models import Page
from wagtail.search import index

from content import blocks as content_blocks

MAX_DESCRIPTION_WORDS = 30


def validate_description_word_count(value: str) -> None:
    word_count = len(value.split())
    if word_count > MAX_DESCRIPTION_WORDS:
        raise ValidationError(
            f"The description must be {MAX_DESCRIPTION_WORDS} words or fewer "
            f"(it is currently {word_count})."
        )


class BasePage(Page):
    """Fields and panels shared by every page type on the Digital Internal Platform."""

    contact_email: models.EmailField = models.EmailField(
        blank=True,
        help_text="Shown in the publishing information at the bottom of the page.",
    )

    page_updates = StreamField(
        [("page_update", content_blocks.PageUpdateBlock())],
        blank=True,
        help_text="Tell readers about useful page changes.",
    )

    publishing_panels = [
        MultiFieldPanel(
            [
                FieldPanel("contact_email"),
                FieldPanel("page_updates"),
            ],
            heading="Publishing information",
            classname="collapsed",
        ),
    ]

    class Meta:
        abstract = True


class ContentPage(BasePage):
    """A page of guidance, policy or how-to content.

    Most pages on the Digital Internal Platform are this type: a title, a short description and
    a body made of headings, rich text and tables.
    """

    parent_page_types = ["home.HomePage", "content.SectionPage", "content.ContentPage"]
    subpage_types = ["content.ContentPage"]

    description: models.TextField = models.TextField(
        blank=True,
        validators=[validate_description_word_count],
        help_text=(
            f"A summary of the page, no more than {MAX_DESCRIPTION_WORDS} words. "
            "Shown under the title and used by search."
        ),
    )

    body = StreamField(
        [
            ("heading2", content_blocks.Heading2Block()),
            ("heading3", content_blocks.Heading3Block()),
            ("text_section", content_blocks.TextBlock()),
            (
                "data_table",
                content_blocks.DataTableBlock(
                    help_text="Only use this for tabular data, not for layout."
                ),
            ),
        ],
        blank=True,
    )

    content_panels = (
        Page.content_panels
        + [
            FieldPanel("description"),
            FieldPanel("body"),
        ]
        + BasePage.publishing_panels
    )

    search_fields = Page.search_fields + [
        index.SearchField("description"),
    ]

    @property
    def headings(self) -> list[str]:
        """Level 2 headings, used for the "On this page" list."""
        return [block.value for block in self.body if block.block_type == "heading2"]


class SectionPage(BasePage):
    """An index page that lists the pages below it."""

    parent_page_types = ["home.HomePage", "content.SectionPage"]
    subpage_types = ["content.SectionPage", "content.ContentPage"]

    intro: models.TextField = models.TextField(
        blank=True,
        help_text="A short introduction shown above the list of pages.",
    )

    content_panels = (
        Page.content_panels + [FieldPanel("intro")] + BasePage.publishing_panels
    )

    def get_context(self, request, *args, **kwargs):
        context = super().get_context(request, *args, **kwargs)
        context["child_pages"] = self.get_children().live().specific()
        return context
