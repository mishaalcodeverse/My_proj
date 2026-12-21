from .vision import VisionClient
from .analysis_tools import image_checks, extract_text
from .prompts import analysis_prompt, chat_prompt

class ScreenSenseAgent:
    """Small agent that coordinates image checks, OCR, vision reasoning and follow-up Q&A."""
    def __init__(self, settings):
        self.settings = settings
        self.vision = VisionClient(settings)

    def analyze(self, image, category, context=""):
        checks = image_checks(image)
        ocr_text = extract_text(image)
        prompt = analysis_prompt(category, context, ocr_text, checks)
        try:
            report = self.vision.ask(image, prompt)
            return {"report": report, "ocr_text": ocr_text, "checks": checks, "error": None}
        except Exception as exc:
            return {
                "report": "## AI analysis could not be completed\\n\\n" + str(exc) +
                          "\\n\\nImage checks and OCR (if available) are still shown below.",
                "ocr_text": ocr_text, "checks": checks, "error": str(exc)
            }

    def ask(self, image, result, question):
        if result.get("error"):
            return "AI vision model abhi connect nahi hai. Pehle sidebar mein provider/model settings theek karein. " + result["error"]
        prompt = chat_prompt(result.get("report", ""), question)
        try:
            return self.vision.ask(image, prompt)
        except Exception as exc:
            return "Question ka jawab generate nahi ho saka: " + str(exc)
