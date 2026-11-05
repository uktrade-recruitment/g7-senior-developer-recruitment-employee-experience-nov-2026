from django.core.paginator import EmptyPage, PageNotAnInteger, Paginator
from django.views.generic import TemplateView
from wagtail.models import Page

from search.forms import SearchForm

# To enable logging of search queries for use with the "Promoted search results" module
# <https://docs.wagtail.org/en/stable/reference/contrib/searchpromotions.html>
# uncomment the following line and the lines indicated in get_context_data
# (after adding wagtail.contrib.search_promotions to INSTALLED_APPS):

# from wagtail.contrib.search_promotions.models import Query


class SearchView(TemplateView):
    template_name = "search/search.html"
    paginate_by = 10

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        form = SearchForm(self.request.GET)
        search_query = form.cleaned_data["query"] if form.is_valid() else None
        page = self.request.GET.get("page", 1)

        # Search
        if search_query:
            search_results = Page.objects.live().search(search_query)

            # To log this query for use with the "Promoted search results" module:

            # query = Query.get(search_query)
            # query.add_hit()

        else:
            search_results = Page.objects.none()

        # Pagination
        paginator = Paginator(search_results, self.paginate_by)
        try:
            search_results = paginator.page(page)
        except PageNotAnInteger:
            search_results = paginator.page(1)
        except EmptyPage:
            search_results = paginator.page(paginator.num_pages)

        context.update(
            {
                "form": form,
                "search_query": search_query,
                "search_results": search_results,
            }
        )
        return context
