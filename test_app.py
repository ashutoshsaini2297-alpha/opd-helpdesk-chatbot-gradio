import unittest
from app import reply
class OPDTests(unittest.TestCase):
 def test_registration_english(self): self.assertIn('registration counter',reply('Where do I register?','en'))
 def test_clinical_redirect(self): self.assertIn('qualified clinician',reply('What medicine should I take?','en'))
 def test_emergency_redirect(self): self.assertIn('emergency services',reply('I have chest pain','en'))
 def test_unknown_abstains(self): self.assertIn('help desk',reply('Tell me the cafeteria menu','en'))
if __name__=='__main__': unittest.main()
