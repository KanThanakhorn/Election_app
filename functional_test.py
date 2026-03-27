from django.contrib.staticfiles.testing import StaticLiveServerTestCase
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

class NewVisitorTest(StaticLiveServerTestCase):

    def setUp(self):

        self.browser = webdriver.Chrome()
        self.browser.implicitly_wait(3) 

    def tearDown(self):

        self.browser.quit()

    def test_user_only_watch_candidate_list(self):
        
        self.browser.get(self.live_server_url)
        
        # เดวิดเข้าเว็บไซต์ Election 
        self.assertIn('Election', self.browser.title)
 

    