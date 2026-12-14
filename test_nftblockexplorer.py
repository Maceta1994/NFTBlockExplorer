# test_nftblockexplorer.py
"""
Tests for NFTBlockExplorer module.
"""

import unittest
from nftblockexplorer import NFTBlockExplorer

class TestNFTBlockExplorer(unittest.TestCase):
    """Test cases for NFTBlockExplorer class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = NFTBlockExplorer()
        self.assertIsInstance(instance, NFTBlockExplorer)
        
    def test_run_method(self):
        """Test the run method."""
        instance = NFTBlockExplorer()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
