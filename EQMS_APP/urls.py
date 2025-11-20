from django.contrib import admin
from django.urls import path, include
from EQMS_APP import views
from .views import *



urlpatterns = [
    path("", views.index, name="index"),
    path("loads", views.loads, name="loads"),
    path("countdisp", views.countdisp, name="countdisp"),
    path('inc/<str:id>',views.inc,name='inc'),
    path('dec/<str:id>',views.dec,name='dec'),
    path('reset/<str:id>',views.reset,name='reset'),
    path('setsCount/<str:id>',views.setsCount,name='setsCount'),
    path("uLogOut", views.uLogOut, name="uLogOut"),
    
    
]
