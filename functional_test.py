from django.contrib.staticfiles.testing import StaticLiveServerTestCase
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from election.models import Candidate

class NewVisitorTest(StaticLiveServerTestCase):

    def setUp(self):

        self.anu = Candidate.objects.create(name="อนุ", score=198)
        self.yod = Candidate.objects.create(name="ยศ", score=60)
        self.nut = Candidate.objects.create(name="นัท", score=120)

        self.browser = webdriver.Chrome()
        self.browser.implicitly_wait(3) 

    def tearDown(self):

        self.browser.quit()

    def test_user_only_watch_candidate_list(self):
        
        self.browser.get(self.live_server_url)

        # เดวิดเข้าเว็บไซต์ Election 
        self.assertIn('Election', self.browser.title)

        # เดวิดเห็นชื่อผู้สมัคร 3 คน คือ อนุ, ยศ, นัท

        candiate1 = self.browser.find_element(By.ID, f'candidate-name-{self.anu.id}')
        self.assertEqual(candiate1.text, "อนุ")

        candiate2 = self.browser.find_element(By.ID, f'candidate-name-{self.yod.id}')
        self.assertEqual(candiate2.text, "ยศ")

        candiate3 = self.browser.find_element(By.ID, f'candidate-name-{self.nut.id}')
        self.assertEqual(candiate3.text, "นัท")

        # เดวิดเห็นคะแนนของอนุมี 198 คะแนน, นัทมี 120 คะแนน และ ยศมี 60 คะแนน

        score1 = self.browser.find_element(By.ID, f'candidate-score-{self.anu.id}').text
        self.assertEqual(int(score1), 198)

        score2 = self.browser.find_element(By.ID, f'candidate-score-{self.yod.id}').text
        self.assertEqual(int(score2), 60)

        score3 = self.browser.find_element(By.ID, f'candidate-score-{self.nut.id}').text
        self.assertEqual(int(score3), 120)

        # เดวิดเสียใจเพราะเชียร์นัทแต่กลับโดนอนุแซงขาดรอย จึงปิดเว็บไซต์และกลับไปนอน

class NewVisitorWacthAndVoteTest(StaticLiveServerTestCase):

    def setUp(self):

        self.anu = Candidate.objects.create(name="อนุ", score=80)
        self.yod = Candidate.objects.create(name="ยศ", score=40)
        self.nut = Candidate.objects.create(name="นัท", score=90)

        self.browser = webdriver.Chrome()
        self.browser.implicitly_wait(3) 

    def tearDown(self):

        self.browser.quit()

    def test_user_only_watch_candidate_list(self):
        
        self.browser.get(self.live_server_url)

        # คริสเข้าเว็บไซต์ Election 
        self.assertIn('Election', self.browser.title)

        # คริสเห็นชื่อผู้สมัคร 3 คน คือ อนุ, ยศ, นัท

        candiate1 = self.browser.find_element(By.ID, f'candidate-name-{self.anu.id}')
        self.assertEqual(candiate1.text, "อนุ")

        candiate2 = self.browser.find_element(By.ID, f'candidate-name-{self.yod.id}')
        self.assertEqual(candiate2.text, "ยศ")

        candiate3 = self.browser.find_element(By.ID, f'candidate-name-{self.nut.id}')
        self.assertEqual(candiate3.text, "นัท")

        # คริสเห็นคะแนนของอนุมี 80 คะแนน, นัทมี 90 คะแนน และ ยศมี 40 คะแนน

        score1 = self.browser.find_element(By.ID, f'candidate-score-{self.anu.id}').text
        self.assertEqual(int(score1), 80)

        score2 = self.browser.find_element(By.ID, f'candidate-score-{self.yod.id}').text
        self.assertEqual(int(score2), 40)

        score3 = self.browser.find_element(By.ID, f'candidate-score-{self.nut.id}').text
        self.assertEqual(int(score3), 90)

        # คริสเชียร์อนุสุดใจจึงมองหาปุ่มโหวตเพราะจะไปโหวตให้อนุ

        self.browser.find_element(By.ID, 'vote-btn').click()

        self.assertIn('Vote', self.browser.title)

        # คริสเห็นแบบฟอร์มให้เลือกโหวตนายก มีชื่อ อนุ, ยศ และ นัท

        choice_label1 = self.browser.find_element(By.ID, f'label-{self.anu.id}')
        self.assertIn("อนุ", choice_label1.text)

        choice_label2 = self.browser.find_element(By.ID, f'label-{self.yod.id}')
        self.assertIn("ยศ", choice_label2.text )

        choice_label3 = self.browser.find_element(By.ID, f'label-{self.nut.id}')
        self.assertIn("นัท", choice_label3.text )

        # คริสกดที่ชื่ออนุ และทำการกดปุ่มโหวต เพื่อทำการโหวต

        self.browser.find_element(By.ID, f'choice-{self.anu.id}').click()
        self.browser.find_element(By.ID, 'submit-btn').click()

        # คริสกลับมาหน้าผลเลือกตั้งและเห็นว่าคะแนนของอนุเพิ่มมา 1 คะแนน

        self.assertIn('Election', self.browser.title)

        score_anu = self.browser.find_element(By.ID, f'candidate-score-{self.anu.id}').text
        self.assertEqual(int(score_anu), 81)

        # คริสสวดมนต์ให้อนุชนะ ปิดเว็บไซต์ และกลับไปนอน

    