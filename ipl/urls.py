"""
URL configuration for ipl project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from csk.views import *
from dc.views import *
from gt.views import *
from kkr.views import *
from lsg.views import *
from mi.views import *
from pk.views import *
from rcb.views import *
from rr.views import *
from srh.views import *
from captain.views import *
from vicecaptains.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('cskcaptain/',cskcaptain,name='cskcaptain'),
    path('cskvicecaptain/',cskvicecaptain,name='cskvicecaptain'),
    path('dccaptain/',dccaptain,name='dccaptain'),
    path('dcvicecaptain/',dcvicecaptain,name='dcvicecaptain'),
    path('gtcaptain/',gtcaptain,name='gtcaptain'),
    path('gtvicecaptain/',gtvicecaptain,name='gtvicecaptain'),
    path('kkrcaptain/',kkrcaptain,name='kkrcaptain'),
    path('kkrvicecaptain/',kkrvicecaptain,name='kkrvicecaptain'),
    path('lsgcaptain/',lsgcaptain,name='lsgcaptain'),
    path('lsgvicecaptain/',lsgvicecaptain,name='lsgvicecaptain'),
    path('micaptain/',micaptain,name='micaptain'),
    path('mivicecaptain/',mivicecaptain,name='mivicecaptain'),
    path('pkcaptain/',pkcaptain,name='pkcaptain'),
    path('pkvicecaptain/',pkvicecaptain,name='pkvicecaptain'),
    path('rcbcaptain/',rcbcaptain,name='rcbcaptain'),
    path('rcbvicecaptain/',rcbvicecaptain,name='rcbvicecaptain'),
     path('rrcaptain/',rrcaptain,name='rrcaptain'),
    path('rrvicecaptain/',rrvicecaptain,name='rrvicecaptain'),
    path('srhcaptain/',srhcaptain,name='srhcaptain'),
    path('srhvicecaptain/',srhvicecaptain,name='srhvicecaptain'),
    path('captains/',captains,name='captains'),
    path('vicecaptains/',vicecaptains,name='vicecaptains')
]
