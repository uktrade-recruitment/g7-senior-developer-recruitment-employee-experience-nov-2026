from wagtail import blocks
from wagtail.contrib.table_block.blocks import TableBlock


RICH_TEXT_FEATURES = [
    "bold",
    "italic",
    "ol",
    "ul",
    "link",
]


class HeadingBlock(blocks.CharBlock):
    """A section heading. Base class for the heading levels below."""

    class Meta:
        icon = "title"
        classname = "full title"


class Heading2Block(HeadingBlock):
    class Meta:
        label = "Heading 2"
        template = "blocks/heading_2.html"


class Heading3Block(HeadingBlock):
    class Meta:
        label = "Heading 3"
        template = "blocks/heading_3.html"


class TextBlock(blocks.RichTextBlock):
    """A rich text content block."""

    class Meta:
        icon = "edit"

    def __init__(self, *args, **kwargs):
        kwargs["features"] = kwargs.get("features", RICH_TEXT_FEATURES)
        super().__init__(*args, **kwargs)


class DataTableBlock(TableBlock):
    """A simple table block. Only for tabular data, not for layout."""

    class Meta:
        icon = "table"


class PageUpdateBlock(blocks.StructBlock):
    """A note about a change made to a page."""

    update_time = blocks.DateTimeBlock()
    name = blocks.CharBlock(required=False, help_text="Who made the change")
    note = blocks.CharBlock(required=False, help_text="What changed")

    class Meta:
        icon = "thumbtack"
        label = "Page update"
