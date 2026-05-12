from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def rcbcaptain(request):
    return HttpResponse('''<h1>RCB Captain</h1>
                        <h3>Patidar</h3>''')

def rcbvicecaptain(request):
    return HttpResponse('''<h1>RCB Vice Captain</h1>
                        <h3>Kohli</h3>''')