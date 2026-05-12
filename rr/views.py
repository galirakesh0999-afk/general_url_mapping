from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def rrcaptain(request):
    return HttpResponse('''<h1>RR Captain</h1>
                        <h3>Parag</h3>''')

def rrvicecaptain(request):
    return HttpResponse('''<h1>RR Vice Captain</h1>
                        <h3>Jadeja</h3>''')