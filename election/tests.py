from django.test import TestCase
from django.urls import reverse
from .models import Candidate

class HomePageTest(TestCase):
    def test_page_title_is_election(self):

        response = self.client.get(reverse('home'))
        
        self.assertContains(response, "<title>Election</title>")

    def test_candidate_list_displayed(self):
        
        # เพิ่มข้อมูลใน database
        Candidate.objects.create(name="Somsak", score=100)
        Candidate.objects.create(name="Somchai", score=50)

        response = self.client.get(reverse('home'))
        
        # เช็กว่ามีชื่อปรากฏอยู่ไหม
        self.assertContains(response, "Somsak")
        self.assertContains(response, "Somchai")

        # เช็กว่ามีคะแนนโชว์ไหม
        self.assertContains(response, 100)
        self.assertContains(response, 50)

class VotePageTest(TestCase):
    def test_page_title_is_vote(self):

        response = self.client.get(reverse('vote'))
        
        self.assertContains(response, "<title>Vote</title>")

    def test_candidate_list_displayed(self):
        
        # เพิ่มข้อมูลใน database
        Candidate.objects.create(name="Somsak", score=100)
        Candidate.objects.create(name="Somchai", score=50)

        response = self.client.get(reverse('vote'))
        
        # เช็กว่ามีชื่อปรากฏอยู่ไหม
        self.assertContains(response, "Somsak")
        self.assertContains(response, "Somchai")

