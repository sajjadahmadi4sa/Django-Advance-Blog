from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from django.core.cache import cache
import time
from .tasks import SendEmail
import requests


def send_email(request):
    SendEmail.delay()
    return HttpResponse("<h1>Done Sending</h1>")


def test(request):
    if cache.get("test_delay_api") is None:
        response = requests.get(
            "http://host.docker.internal:4500/test/delay/5")
        cache.set("test_delay_api", response.json(),60)
    return JsonResponse(cache.get("test_delay_api"))