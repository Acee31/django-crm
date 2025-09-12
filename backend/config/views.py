from django.http import HttpRequest, HttpResponse
from django.shortcuts import render, redirect


def index(request: HttpRequest) -> HttpResponse:
    if request.user.is_authenticated:
        return render(request, "users/index.html")
    return redirect("users:login")