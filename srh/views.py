from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def srhcaptain(request):
    return HttpResponse('''<h1>SRH Captain</h1>
                        <h3>Pat Cummins</h3>''')

def srhvicecaptain(request):
    return HttpResponse('''<h1>SRH Vice Captain</h1>
                        <h3>Ishan Kishan</h3>''')