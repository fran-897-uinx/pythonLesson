import unittest
from test_app import userDetails



class Testfunccase(unittest.TestCase):
    """Testin my function"""
    def test_details(self):
        """how does the detail function works"""
        new_student = userDetails("john","mark", "Imo", "igbo")
        self.assertEqual(new_student, ('username: ', 'john mark', 'tribe: ', 'Imo', 'languages: ', ('igbo',)) )
        
    def test_second_details(self):
        """how does the detail function works"""
        new_student = userDetails("Lisa","Jane", "Lagos", "igbo","english","germany")
        self.assertEqual(new_student, ('username: ', 'Lisa Jane', 'tribe: ', 'Lagos', 'languages: ', ('igbo','english', 'germany')) )

if __name__ == "__main__":
    unittest.main()