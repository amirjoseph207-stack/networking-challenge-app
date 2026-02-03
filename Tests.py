import unittest
from challenge_engine import Challenge, ChallengeEngine


class TestChallengeEngine(unittest.TestCase):
    
    def setUp(self):
        self.challenge = Challenge(
            title="Neue Kontakte knüpfen",
            min_contacts=2
        )
    def test_is_challenge_completed(self):
            self.assertFalse(
            ChallengeEngine.is_challenge_completed(1, self.challenge)
        )
            self.assertTrue(
            ChallengeEngine.is_challenge_completed(2, self.challenge)
        )
    
    def tet_progress_ratio(self):
            self.assertEqual(
            ChallengeEngine.progress_ratio(1, self.challenge),
            0.5 
        )
        self.assertEqual(
            ChallengeEngine.progress_ratio(3, self.challenge),
            1.0
        )
    def test_calculate_streak(self):
        completed_weeks = [True, True, False, True]    
        self.assertEqual(
             ChallengeEngine.calculate_streak(completed_weeks),
             1
        )
        
        
if __name__ == "_main__":
    unittest.main()        
            
