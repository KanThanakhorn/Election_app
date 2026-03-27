from django.shortcuts import render
from .models import Candidate

# Create your views here.

home_path = '/home/vboxuser/Desktop/coding/election_prj/myproject/election/templates/election/home.html'
vote_path = '/home/vboxuser/Desktop/coding/election_prj/myproject/election/templates/election/vote.html'

def home_page(request):

    candidates = Candidate.objects.all() # ดึงมาทั้งหมด

    return render(request, home_path, {'candidates': candidates})

def vote_page(request):

    candidates = Candidate.objects.all() # ดึงมาทั้งหมด
    
    return render(request, vote_path, {'candidates': candidates})
