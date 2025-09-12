"""File contains custom view for users app."""

from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.views import LoginView, LogoutView
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect
from django.urls import reverse_lazy


class CustomLoginView(LoginView):
    """Custom login view."""

    template_name = "registration/login.html"
    authentication_form = AuthenticationForm
    success_url = reverse_lazy("index")

    def dispatch(self, request: HttpRequest, *args, **kwargs) -> HttpResponse:
        """Override dispatch to redirect authenticated users to the success URL."""
        if request.user.is_authenticated:
            return redirect(self.success_url)
        return super().dispatch(request, *args, **kwargs)


class CustomLogoutView(LogoutView):
    """Custom logout view."""

    next_page = reverse_lazy("users:login")

    def dispatch(self, request: HttpRequest, *args, **kwargs):
        """Override dispatch to allow GET requests for logout."""
        if request.method == "GET":
            return self.post(request, *args, **kwargs)
        return super().dispatch(request, *args, **kwargs)
