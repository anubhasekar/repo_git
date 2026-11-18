from django.urls import path
from .import views
from app import views


urlpatterns=[
    path('',views.home,name='home'),
    path('home/',views.home,name='home'),
    path('homeA/',views.home,name='home'),
    path('HomeB/',views.HomeB,name='HomeB'),
    path('HomeC/',views.HomeC,name='HomeC'),
    path('HomeD/',views.HomeD,name='HomeD'),
    path('about/',views.about,name='about'),
    path('aboutA/',views.aboutA,name='aboutA'),
    path('solarenergy/',views.solarenergy,name='solarenergy'),
    path('projects/',views.projects,name='projects'),
    path('blog/',views.blog,name='blog'),
    path('solutionslist/',views.solutionslist,name='solutionslist'),
    path('contactus/',views.contactus,name='contactus'),
    
]