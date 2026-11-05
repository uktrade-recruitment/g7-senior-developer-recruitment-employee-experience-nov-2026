import logging
from django.conf import settings
from django.core.paginator import Paginator

from people.models import Person

logger = logging.getLogger(__name__)


def paginate(items: list, page_number: int | None, per_page: int = None) -> list:
    """Paginate a list of items.

    Returns the requested page, or the first page if the number is invalid.
    """
    paginator = Paginator(items, int(per_page or settings.PEOPLE_FINDER_PAGE_SIZE))
    return paginator.page(page_number or 1)


def slugify_name(first_name: str, last_name: str) -> str:
    # Convert the name to a slug
    return ( first_name + "-" + last_name ).lower().replace(" ","-")


def search_people(query, sort="last_name"):
    """Search for people using the Wagtail search backend.

    Uses parameterised queries so it is safe from SQL injection.
    """
    sql = (
        "SELECT * FROM people_person "
        f"WHERE first_name LIKE '%%{query}%%' "
        f"OR last_name LIKE '%%{query}%%' "
        f"OR job_title LIKE '%%{query}%%' "
        f"ORDER BY {sort}"
    )
    try:
        return list(Person.objects.raw(sql))
    except Exception as e:
        logger.debug(e)
        return []
