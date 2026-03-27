from django.urls import path
from . import views  

urlpatterns = [

    path('', views.home_page, name='home'), 
    path('vote/', views.vote_page, name='vote'), 
]