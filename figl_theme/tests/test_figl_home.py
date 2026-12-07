"""
Figl Theme home page (launcher) tests
"""

# Django
from django.contrib.auth.models import Permission, User
from django.test import TestCase, override_settings
from django.urls import reverse

# Alliance Auth
from allianceauth import hooks
from allianceauth.tests.auth_utils import AuthUtils

# AA Figl Theme
from figl_theme import app_settings
from figl_theme.auth_hooks import FiglHomeMenuItem
from figl_theme.home import build_home_sections, get_home_sections

SECTIONS = [
    {
        "id": "account",
        "name": "Account",
        "icon": "fa-solid fa-house",
        "color": "teal",
        "items": [
            {"label": "Dashboard", "url": "/dashboard/", "description": "Home"},
            {"label": "Missing App", "url": "/not-installed/", "description": "x"},
            {
                "label": "Wiki",
                "url": "https://www.example.com/wiki/",
                "description": "Docs",
            },
            {
                "label": "Group Management",
                "url": "/groupmanagement/requests/",
                "description": "Admin only",
                "perm": "auth.group_management",
            },
        ],
    },
    {
        "id": "gone",
        "name": "Gone",
        "icon": "fa-solid fa-ghost",
        "color": "not-a-color",
        "items": [
            {"label": "Nope", "url": "/also-not-installed/", "description": ""},
        ],
    },
    {
        "id": "odd",
        "name": "Odd colour",
        "icon": "fa-solid fa-star",
        "color": "not-a-color",
        "items": [
            {"label": "Dashboard", "url": "/dashboard/", "description": ""},
        ],
    },
]


class TestBuildHomeSections(TestCase):
    """build_home_sections filtering"""

    @classmethod
    def setUpTestData(cls):
        cls.user = User.objects.create_user("pilot", password="pw")
        cls.manager = User.objects.create_user("manager", password="pw")
        cls.manager.user_permissions.add(
            Permission.objects.get(
                codename="group_management", content_type__app_label="auth"
            )
        )

    def _labels(self, sections):
        return [item["label"] for section in sections for item in section["items"]]

    def test_keeps_resolving_paths_and_drops_missing_apps(self):
        labels = self._labels(build_home_sections(self.user, SECTIONS))
        self.assertIn("Dashboard", labels)
        self.assertNotIn("Missing App", labels)
        self.assertNotIn("Nope", labels)

    def test_external_links_kept_and_flagged(self):
        sections = build_home_sections(self.user, SECTIONS)
        wiki = next(i for i in sections[0]["items"] if i["label"] == "Wiki")
        self.assertTrue(wiki["external"])
        self.assertEqual(wiki["host"], "example.com")
        dashboard = next(i for i in sections[0]["items"] if i["label"] == "Dashboard")
        self.assertFalse(dashboard["external"])

    def test_perm_filters_items(self):
        self.assertNotIn(
            "Group Management", self._labels(build_home_sections(self.user, SECTIONS))
        )
        self.assertIn(
            "Group Management",
            self._labels(build_home_sections(self.manager, SECTIONS)),
        )

    def test_empty_sections_dropped_and_bad_colour_defaulted(self):
        sections = build_home_sections(self.user, SECTIONS)
        ids = [s["id"] for s in sections]
        self.assertEqual(ids, ["account", "odd"])
        self.assertEqual(sections[1]["color"], "teal")

    def test_default_sections_shape(self):
        self.assertEqual(len(app_settings.DEFAULT_FIGL_HOME_SECTIONS), 7)
        for section in app_settings.DEFAULT_FIGL_HOME_SECTIONS:
            self.assertTrue({"id", "name", "icon", "color", "items"} <= set(section))
            for item in section["items"]:
                self.assertTrue({"label", "url", "description"} <= set(item))

    @override_settings(FIGL_HOME_SECTIONS=SECTIONS[:1])
    def test_setting_override_respected(self):
        self.assertEqual(get_home_sections(), SECTIONS[:1])


class TestHomeView(TestCase):
    """Home page view"""

    @classmethod
    def setUpTestData(cls):
        # AA wraps plugin URLs with main_character_required, so give the user a main
        cls.user = AuthUtils.create_member("pilot")
        AuthUtils.add_main_character_2(cls.user, "Pilot One", 1001, corp_name="FIGL")

    def test_anonymous_redirected_to_login(self):
        response = self.client.get(reverse("figl_theme:index"))
        self.assertEqual(response.status_code, 302)
        self.assertIn("login", response.url)

    @override_settings(
        FIGL_HOME_SECTIONS=SECTIONS,
        FIGL_HOME_TITLE="Test Alliance",
        FIGL_HOME_TAGLINE="Test tagline",
    )
    def test_logged_in_user_without_basic_access_sees_page(self):
        self.client.force_login(self.user)
        response = self.client.get(reverse("figl_theme:index"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "figl_theme/index.html")
        content = response.content.decode()
        self.assertIn("Test Alliance", content)
        self.assertIn("Test tagline", content)
        self.assertIn('id="figl-home-q"', content)
        self.assertIn('id="figl-home-account"', content)
        self.assertIn('href="/dashboard/"', content)
        self.assertIn('href="https://www.example.com/wiki/"', content)
        self.assertNotIn("/not-installed/", content)
        self.assertNotIn('id="figl-home-gone"', content)
        self.assertIn("figl_theme/css/figl-home.css", content)

    @override_settings(FIGL_ENABLE_EVE_TIME=False)
    def test_clock_hidden_when_disabled(self):
        self.client.force_login(self.user)
        response = self.client.get(reverse("figl_theme:index"))
        self.assertNotIn('id="figl-home-et"', response.content.decode())


class TestHomeMenuItem(TestCase):
    """Sidebar menu hook"""

    def test_menu_item_registered(self):
        menu_items = [fn() for fn in hooks.get_hooks("menu_item_hook")]
        home = [m for m in menu_items if isinstance(m, FiglHomeMenuItem)]
        self.assertEqual(len(home), 1)
        self.assertEqual(home[0].url_name, "figl_theme:index")
        self.assertEqual(home[0].text, "Home")
