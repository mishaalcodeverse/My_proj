import io
import cv2
import numpy as np
from PIL import Image

def image_checks(image: Image.Image) -> dict:
    arr = np.array(image.convert("RGB"))
    h, w = arr.shape[:2]
    gray = cv2.cvtColor(arr, cv2.COLOR_RGB2GRAY)
    edges = cv2.Canny(gray, 80, 160)
    edge_ratio = float(np.count_nonzero(edges) / edges.size)
    brightness = float(np.mean(gray))
    contrast = float(np.std(gray))
    return {
        "image_width_px": int(w),
        "image_height_px": int(h),
        "aspect_ratio": round(w / h, 3) if h else None,
        "average_brightness_0_255": round(brightness, 1),
        "contrast_stddev": round(contrast, 1),
        "edge_density": round(edge_ratio, 4),
        "notes": [
            "These are image-level signals, not proof of a software defect.",
            "Low contrast or unusual edge density should be reviewed in context."
        ]
    }

def extract_text(image: Image.Image) -> str:
    try:
        import pytesseract
        return pytesseract.image_to_string(image)
    except Exception:
        return ""
