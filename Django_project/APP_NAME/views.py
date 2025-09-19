from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def index(request):
    return HttpResponse ("Hey you, Wassup!")
def learn(request):
    return HttpResponse ("We need to get this Django shi")
def cs50(request):
    return HttpResponse ("Can't imagine they from Harvard")
def greet(request, name):
    return HttpResponse(f"Hello, {name.capitalize()}! How's you doing uh?")