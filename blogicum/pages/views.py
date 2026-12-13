"""View-классы и обработчики ошибок приложения pages."""

from django.shortcuts import render
from django.views.generic import TemplateView


class AboutView(TemplateView):
    """Отображает страницу «О проекте»."""

    template_name = 'pages/about.html'


class RulesView(TemplateView):
    """Отображает страницу «Правила»."""

    template_name = 'pages/rules.html'


def page_not_found(request, exception):
    """Отображает кастомную страницу ошибки 404."""
    return render(request, 'pages/404.html', status=404)


def server_error(request):
    """Отображает кастомную страницу ошибки 500."""
    return render(request, 'pages/500.html', status=500)


def csrf_failure(request, reason=''):
    """Отображает кастомную страницу ошибки 403 CSRF."""
    return render(request, 'pages/403csrf.html', status=403)
