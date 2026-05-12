from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def kkrcaptain(request):
    return HttpResponse('''<h1>KKR Captain</h1>
                        <h3>Rahane</h3>''')

def kkrvicecaptain(request):
    return HttpResponse('''<h1>KKR Vice Captain</h1>
                        <h3>Narine</h3>''')