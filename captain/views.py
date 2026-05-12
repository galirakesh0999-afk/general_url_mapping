from django.shortcuts import render

# Create your views here.

from django.http import HttpResponse

def captains(request):
    return HttpResponse('''<h1>CSK Captain</h1>
                        <h3>M S Dhoni</h3>
                        <h1>DC Captain</h1>
                        <h3>Axar Patel</h3>
                        <h1>GT Captain</h1>
                        <h3>Gill</h3>
                        <h1>KKR Captain</h1>
                        <h3>Rahane</h3>
                        <h1>LSG captain</h1>
                        <h3>Pant</h3>
                        <h1>MI Captain</h1>
                        <h3>Hardhik</h3>
                        <h1>PK Captain</h1>
                        <h3>Iyer</h3>
                        <h1>RCB Captain</h1>
                        <h3>Patidar</h3>
                        <h1>RR Captain</h1>
                        <h3>Parag</h3>
                        <h1>SRH Captain</h1>
                        <h3>Pat Cummins</h3>''')


#all h1 tags are for heading and bold text

#all h3 tags are for lower case but for little bold text
