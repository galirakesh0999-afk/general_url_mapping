from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def micaptain(request):
    return HttpResponse('''<h1>MI Captain</h1>
                        <h3>Hardhik</h3>''')

def mivicecaptain(request):
    return HttpResponse('''<h1>MI Captain</h1>
                        <h3>Surya</h3>''')