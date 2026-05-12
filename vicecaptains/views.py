from django.shortcuts import render

# Create your views here.

from django.http import HttpResponse

def vicecaptains(request):
    return HttpResponse('''<h1>CSK Vice Captain</h1>
                        <h3>Ruthraj Gaikwad</h3>
                        <h1>DC Vice Captain</h1>
                        <h3>K L Rahul</h3>
                        <h1>GT Vice Captain</h1>
                        <h3>Rashid Khan</h3>
                        <h1>KKR Vice Captain</h1>
                        <h3>Narine</h3>
                        <h1>LSG Vice Captain</h1>
                        <h3>Pooran</h3>
                        <h1>MI Captain</h1>
                        <h3>Surya</h3>
                        <h1>PK Vice Captain</h1>
                        <h3>Arshadeep</h3>
                        <h1>RCB Vice Captain</h1>
                        <h3>Kohli</h3>
                        <h1>RR Vice Captain</h1>
                        <h3>Jadeja</h3>
                        <h1>SRH Vice Captain</h1>
                        <h3>Ishan Kishan</h3>''')