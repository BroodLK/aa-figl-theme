"""App Views"""

# Django
from django.conf import settings
from django.contrib.auth.decorators import login_required
from django.core.handlers.wsgi import WSGIRequest
from django.http import HttpResponse
from django.shortcuts import render

# AA Figl Theme
from figl_theme import app_settings
from figl_theme.home import build_home_sections


@login_required
def index(request: WSGIRequest) -> HttpResponse:
    """
    Home page: a searchable launcher for every auth page, grouped by purpose.
    Open to every logged-in user; each link enforces its own app's permissions.
    :param request:
    :return:
    """

    context = {
        "title": getattr(settings, "FIGL_HOME_TITLE", app_settings.FIGL_HOME_TITLE),
        "tagline": getattr(
            settings, "FIGL_HOME_TAGLINE", app_settings.FIGL_HOME_TAGLINE
        ),
        "sections": build_home_sections(request.user),
    }

    return render(request, "figl_theme/index.html", context)
