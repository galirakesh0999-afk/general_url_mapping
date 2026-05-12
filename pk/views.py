from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def pkcaptain(request):
    return HttpResponse('''<h1>PK Captain</h1>
                        <h3>Iyer</h3>''')

def pkvicecaptain(request):
    return HttpResponse('''<h1>PK Vice Captain</h1>
                        <h3>Arshadeep</h3>''')