from django.contrib.auth import get_user_model
from django.core.management import CommandError, call_command
from django.test import TestCase, override_settings

from content.models import ContentPage, SectionPage
from content.seed_data import SECTIONS


EXPECTED_SECTIONS = len(SECTIONS)
EXPECTED_CONTENT_PAGES = sum(len(section["pages"]) for section in SECTIONS)


class SeedPagesTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("seed_pages", verbosity=0)

    def test_creates_sections_and_pages(self):
        self.assertEqual(SectionPage.objects.count(), EXPECTED_SECTIONS)
        self.assertEqual(ContentPage.objects.count(), EXPECTED_CONTENT_PAGES)

    def test_is_idempotent(self):
        call_command("seed_pages", verbosity=0)

        self.assertEqual(SectionPage.objects.count(), EXPECTED_SECTIONS)
        self.assertEqual(ContentPage.objects.count(), EXPECTED_CONTENT_PAGES)

    def test_all_pages_are_live_and_render(self):
        pages = list(SectionPage.objects.all()) + list(ContentPage.objects.all())

        for page in pages:
            with self.subTest(page=page.title):
                self.assertTrue(page.live)
                response = self.client.get(page.url)
                self.assertEqual(response.status_code, 200)
                self.assertContains(response, f"<h1>{page.title}</h1>", html=True)

    def test_home_page_lists_sections(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        for section in SectionPage.objects.all():
            self.assertContains(response, section.title)

    def test_internal_links_are_resolved(self):
        hybrid = ContentPage.objects.get(slug="hybrid-working")
        flexible = ContentPage.objects.get(slug="flexible-working")

        response = self.client.get(hybrid.url)

        self.assertContains(response, f'href="{flexible.url}"')
        self.assertNotContains(response, "[[")

    def test_breadcrumbs_show_ancestors(self):
        page = ContentPage.objects.get(slug="flexible-working")

        response = self.client.get(page.url)

        self.assertContains(response, 'aria-label="Breadcrumbs"')
        self.assertContains(response, page.get_parent().title)

    def test_on_this_page_links_to_heading_anchors(self):
        page = ContentPage.objects.get(slug="flexible-working")

        response = self.client.get(page.url)

        self.assertContains(response, 'href="#how-to-make-a-request"')
        self.assertContains(response, 'id="how-to-make-a-request"')

    def test_tables_are_rendered(self):
        page = ContentPage.objects.get(slug="offices")

        response = self.client.get(page.url)

        self.assertContains(response, "<table")
        self.assertContains(response, "Riverside House")

    def test_publishing_information_is_shown(self):
        page = ContentPage.objects.get(slug="hybrid-working")

        response = self.client.get(page.url)

        self.assertContains(response, "Publishing information")
        self.assertContains(response, page.contact_email)
        self.assertContains(response, "Clarified expectations for team days.")


class DevUserTests(TestCase):
    @override_settings(DEBUG=True)
    def test_creates_superuser_once(self):
        call_command("seed_pages", "--create-dev-user", verbosity=0)
        call_command("seed_pages", "--create-dev-user", verbosity=0)

        users = get_user_model().objects.filter(username="admin")
        self.assertEqual(users.count(), 1)
        self.assertTrue(users.get().is_superuser)
        self.assertTrue(users.get().check_password("dev-password-123"))

    @override_settings(DEBUG=False)
    def test_refuses_to_create_superuser_when_debug_is_off(self):
        with self.assertRaises(CommandError):
            call_command("seed_pages", "--create-dev-user", verbosity=0)

        self.assertFalse(get_user_model().objects.filter(username="admin").exists())

    def test_no_user_is_created_by_default(self):
        call_command("seed_pages", verbosity=0)

        self.assertFalse(get_user_model().objects.filter(username="admin").exists())


class ContentPageTests(TestCase):
    def test_description_over_word_limit_is_invalid(self):
        from django.core.exceptions import ValidationError

        page = ContentPage(
            title="Too long",
            slug="too-long",
            description=" ".join(["word"] * 31),
        )

        with self.assertRaises(ValidationError) as context:
            page.full_clean()

        self.assertIn("description", context.exception.message_dict)

    def test_page_type_hierarchy(self):
        self.assertEqual(
            set(SectionPage.allowed_subpage_models()),
            {SectionPage, ContentPage},
        )
        self.assertEqual(set(ContentPage.allowed_subpage_models()), {ContentPage})
