from PIL import Image
from screensense.analysis_tools import image_checks

def test_image_checks_returns_dimensions():
    image = Image.new("RGB", (640, 480), "white")
    result = image_checks(image)
    assert result["image_width_px"] == 640
    assert result["image_height_px"] == 480
    assert result["aspect_ratio"] == 1.333
