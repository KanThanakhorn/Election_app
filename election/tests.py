from django.test import TestCase
from django.urls import reverse

class HomePageTest(TestCase):
    def test_page_title_is_election(self):

        response = self.client.get(reverse('home'))
        
        self.assertContains(response, "<title>Election</title>")