import pytest
from fastapi.testclient import TestClient
from src.main import app

@pytest.fixture
def client():
    # 'with' triggers the lifespan (startup/shutdown)
    with TestClient(app) as c:
        yield c

def test_index_route(client):
    response = client.get("/")
    assert response.status_code == 200
    assert "PiCam Live Feed" in response.text

def test_video_feed_stream(client):
    # Test that the video feed starts and has correct MJPEG headers
    with client.stream("GET", "/video_feed") as response:
        assert response.status_code == 200
        assert "multipart/x-mixed-replace" in response.headers["content-type"]
        
        # Check for the MJPEG frame boundary in the first few bytes
        # Using iter_raw() or a limited iter_bytes() to ensure we don't hang
        it = response.iter_bytes()
        chunk = next(it)
        assert b"--frame" in chunk

def test_camera_logic():
    from src.camera import Camera
    # The cv2 mock is already set up in conftest.py
    cam = Camera(source=0)
    frame = cam.get_frame()
    assert isinstance(frame, bytes)
    assert len(frame) > 0
    # Stop explicitly
    cam.stop()
