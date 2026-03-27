from django.shortcuts import render
from .models import Candidate
from django.shortcuts import redirect, get_object_or_404

# Create your views here.

home_path = '/home/vboxuser/Desktop/coding/election_prj/myproject/election/templates/election/home.html'
vote_path = '/home/vboxuser/Desktop/coding/election_prj/myproject/election/templates/election/vote.html'

def home_page(request):

    candidates = Candidate.objects.all() # ดึงมาทั้งหมด

    return render(request, home_path, {'candidates': candidates})

def vote_page(request):

    candidates = Candidate.objects.all() # ดึงมาทั้งหมด
    
    return render(request, vote_path, {'candidates': candidates})
    
def vote(request):

    if request.method == 'POST':
        selected_id = request.POST.get('candidate_choice')
        if selected_id:
            # ใช้ get_object_or_404 เพื่อป้องกันกรณี ID ผิดพลาด
            candidate = get_object_or_404(Candidate, pk=selected_id)
            candidate.score += 1
            candidate.save()
            return redirect('home')
    
    # กรณีไม่ได้ส่ง POST หรือไม่ได้เลือกใคร ให้กลับไปที่หน้าแรก
    return redirect('home')
