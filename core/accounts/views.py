# from django.shortcuts import render
from django.http import HttpResponse
from .tasks import SendEmail


def send_email(request):
    SendEmail.delay()
    return HttpResponse("<h1>Done Sending")
 
 
 
 
# Create your views here.
