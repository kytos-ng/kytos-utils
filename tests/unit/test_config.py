"""kytos.utils.config tests."""
import tempfile
import unittest

from kytos.utils.config import KytosConfig


class TestKytosConfig(unittest.TestCase):
    """Test the class KytosConfig."""

    def setUp(self):
        """Execute steps before each tests."""
        with tempfile.TemporaryDirectory() as tmp_dir:
            self.config_file = '{}.kytosrc'.format(tmp_dir)
        self.kytos_config = KytosConfig(self.config_file)

    def test_clear_token(self):
        """Test clear_token method."""
        self.kytos_config.clear_token()

        config = KytosConfig(self.config_file).config
        has_token = config.has_option('auth', 'token')
        self.assertFalse(has_token)

    def test_save_token(self):
        """Test save_token method."""
        self.kytos_config.save_token('user', 'token')

        config = KytosConfig(self.config_file).config
        has_token = config.has_option('auth', 'token')
        self.assertTrue(has_token)
