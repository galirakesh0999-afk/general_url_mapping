from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def dccaptain(request):
    return HttpResponse('''<h1>DC Captain</h1>
                        <h3>Axar Patel</h3>''')

def dcvicecaptain(request):
    return HttpResponse('''<h1>DC Vice Captain</h1>
                        <h3>K L Rahul</h3>''')