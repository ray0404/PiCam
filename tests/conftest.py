import sys
from unittest.mock import MagicMock
import numpy as np

# Setup mock for cv2 before ANY code runs
mock_cv2 = MagicMock()
mock_vc_instance = MagicMock()
# read() returns (True, frame)
mock_vc_instance.read.return_value = (True, np.zeros((100, 100, 3), dtype=np.uint8))
mock_cv2.VideoCapture.return_value = mock_vc_instance
mock_cv2.imencode.return_value = (True, MagicMock(tobytes=lambda: b"fake_jpeg"))

# Inject into sys.modules
sys.modules["cv2"] = mock_cv2

def pytest_configure(config):
    """Setup for the entire test session."""
    pass
