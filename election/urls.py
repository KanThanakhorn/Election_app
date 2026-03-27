from django.urls import path
from . import views  

urlpatterns = [

    path('', views.home_page, name='home'), 
    path('vote_page/', views.vote_page, name='vote_page'), 
    path('vote/', views.vote, name='vote'), 
]