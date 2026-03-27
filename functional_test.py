from django.contrib.staticfiles.testing import StaticLiveServerTestCase
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from election.models import Candidate

class NewVisitorTest(StaticLiveServerTestCase):

    def setUp(self):

        Candidate.objects.create(name="อนุ")
        Candidate.objects.create(name="ยศ")
        Candidate.objects.create(name="นัท")

        self.browser = webdriver.Chrome()
        self.browser.implicitly_wait(3) 

    def tearDown(self):

        self.browser.quit()

    def test_user_only_watch_candidate_list(self):
        
        self.browser.get(self.live_server_url)

        # เดวิดเข้าเว็บไซต์ Election 
        self.assertIn('Election', self.browser.title)

        # เดวิดเห็นชื่อผู้สมัคร 3 คน คือ อนุ, ยศ, นัท

        element1 = self.browser.find_element(By.ID, 'candidate-name-1')
        self.assertEqual(element1.text, "อนุ")

        element2 = self.browser.find_element(By.ID, 'candidate-name-2')
        self.assertEqual(element2.text, "ยศ")

        element3 = self.browser.find_element(By.ID, 'candidate-name-3')
        self.assertEqual(element3.text, "นัท")

    