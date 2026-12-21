import base64
import io
import requests
from PIL import Image

def image_to_base64(image: Image.Image) -> str:
    buf = io.BytesIO()
    image.convert("RGB").save(buf, format="JPEG", quality=88)
    return base64.b64encode(buf.getvalue()).decode("utf-8")

class VisionClient:
    def __init__(self, settings):
        self.settings = settings

    def ask(self, image: Image.Image, prompt: str) -> str:
        if self.settings.provider == "ollama":
            return self._ollama(image, prompt)
        return self._openai_compatible(image, prompt)

    def _ollama(self, image, prompt):
        url = self.settings.ollama_url.rstrip("/") + "/api/chat"
        payload = {
            "model": self.settings.model,
            "stream": False,
            "messages": [{
                "role": "user",
                "content": prompt,
                "images": [image_to_base64(image)]
            }]
        }
        try:
            response = requests.post(url, json=payload, timeout=240)
            response.raise_for_status()
            data = response.json()
            return data.get("message", {}).get("content", "The model returned an empty response.")
        except requests.exceptions.ConnectionError as exc:
            raise RuntimeError("Ollama connect nahi ho raha. Ollama start karein aur vision model pull karein. Details: " + str(exc))
        except requests.exceptions.Timeout:
            raise RuntimeError("Model response timeout ho gaya. Chhota model use karein ya system resources check karein.")
        except requests.exceptions.HTTPError as exc:
            detail = ""
            try: detail = response.text[:500]
            except Exception: pass
            raise RuntimeError(f"Ollama request failed: {exc}. {detail}")

    def _openai_compatible(self, image, prompt):
        if not self.settings.api_key:
            raise RuntimeError("API mode select hai lekin API key enter nahi ki gayi.")
        try:
            from openai import OpenAI
            kwargs = {"api_key": self.settings.api_key}
            if self.settings.api_base:
                kwargs["base_url"] = self.settings.api_base
            client = OpenAI(**kwargs)
            data_url = "data:image/jpeg;base64," + image_to_base64(image)
            response = client.chat.completions.create(
                model=self.settings.model,
                messages=[{"role":"user","content":[
                    {"type":"text","text":prompt},
                    {"type":"image_url","image_url":{"url":data_url}}
                ]}],
                max_tokens=1800
            )
            return response.choices[0].message.content or "The model returned an empty response."
        except ImportError:
            raise RuntimeError("OpenAI package missing. Run: pip install openai")
        except Exception as exc:
            raise RuntimeError(f"Vision API request failed: {exc}")
