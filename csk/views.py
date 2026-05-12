from django.shortcuts import render

# Create your views here.

from django.http import HttpResponse

def cskcaptain(request):
    return HttpResponse('''<h1>CSK Captain</h1>
                        <h3>M S Dhoni</h3>''')

def cskvicecaptain(request):
    return HttpResponse('''<h1>CSK Vice Captain</h1>
                        <h3>Ruthraj Gaikwad</h3>''')
