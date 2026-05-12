from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def lsgcaptain(request):
    return HttpResponse('''<h1>LSG captain</h1>
                        <h3>Pant</h3>''')

def lsgvicecaptain(request):
    return HttpResponse('''<h1>LSG Vice Captain</h1>
                        <h3>Pooran</h3>''')