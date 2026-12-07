"""Build the home page (launcher) sections for a user."""

# Standard Library
from urllib.parse import urlsplit

# Django
from django.conf import settings
from django.urls import Resolver404, resolve

# AA Figl Theme
from figl_theme import app_settings

SECTION_COLORS = ("teal", "info", "danger", "warning", "violet", "muted")


def get_home_sections() -> list:
    """Return the configured home sections (re-read so override_settings works)."""
    return getattr(settings, "FIGL_HOME_SECTIONS", app_settings.FIGL_HOME_SECTIONS)


def _is_external(url: str) -> bool:
    return bool(urlsplit(url).netloc)


def _resolves(path: str) -> bool:
    """True when a site path is served by an installed app."""
    try:
        resolve(urlsplit(path).path)
    except Resolver404:
        return False
    return True


def build_home_sections(user, sections=None) -> list:
    """
    Filter the configured sections down to what this user should see.

    - Site paths are kept only if they resolve (the app is installed).
    - Absolute URLs are always kept and flagged as external.
    - Items with a "perm" are kept only if the user has it.
    - Sections with no remaining items are dropped.
    """
    if sections is None:
        sections = get_home_sections()

    result = []
    for section in sections:
        items = []
        for item in section.get("items", []):
            url = item.get("url", "")
            if not url:
                continue

            perm = item.get("perm")
            if perm and not user.has_perm(perm):
                continue

            external = _is_external(url)
            if not external and not _resolves(url):
                continue

            items.append(
                {
                    "label": item.get("label", ""),
                    "url": url,
                    "description": item.get("description", ""),
                    "external": external,
                    "host": (
                        urlsplit(url).netloc.removeprefix("www.") if external else ""
                    ),
                }
            )

        if not items:
            continue

        color = section.get("color", "teal")
        result.append(
            {
                "id": section.get("id", ""),
                "name": section.get("name", ""),
                "icon": section.get("icon", "fa-solid fa-circle"),
                "color": color if color in SECTION_COLORS else "teal",
                "items": items,
            }
        )

    return result
