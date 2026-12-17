import unittest
import io
from contextlib import redirect_stdout
from main import main

"""
This is the first time im writing tests without previous reference, I'm going to test that the output of main in phase 0 is the expected output
"""

class TestTheTestingFunctionality(unittest.TestCase):
    def test_phase0_main_print(self):
        expected_print = "Hello! We just doing some tests in here"
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            main()
        main_print = buffer.getvalue().strip()
        self.assertEqual(expected_print, main_print)