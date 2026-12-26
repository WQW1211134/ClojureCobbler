# test_clojurecobbler.py
"""
Tests for ClojureCobbler module.
"""

import unittest
from clojurecobbler import ClojureCobbler

class TestClojureCobbler(unittest.TestCase):
    """Test cases for ClojureCobbler class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = ClojureCobbler()
        self.assertIsInstance(instance, ClojureCobbler)
        
    def test_run_method(self):
        """Test the run method."""
        instance = ClojureCobbler()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
