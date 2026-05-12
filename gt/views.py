from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def gtcaptain(request):
    return HttpResponse('''<h1>GT Captain</h1>
                        <h3>Gill</h3>''')

def gtvicecaptain(request):
    return HttpResponse('''<h1>GT Vice Captain</h1>
                        <h3>Rashid Khan</h3>''')