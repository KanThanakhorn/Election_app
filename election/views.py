from django.shortcuts import render

# Create your views here.

home_path = '/home/vboxuser/Desktop/coding/election_prj/myproject/election/templates/election/home.html'

def home_page(request):

    return render(request, home_path)
