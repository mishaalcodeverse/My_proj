# ScreenSense AI

AI-powered screenshot understanding, visible issue detection, recommendations and screenshot-grounded Q&A.

## What is included
- Streamlit upload interface for PNG/JPG/WEBP screenshots.
- Vision-model analysis through local Ollama or an OpenAI-compatible vision API.
- OCR text extraction using Tesseract (optional system installation).
- OpenCV image measurements (dimensions, brightness, contrast, edge density).
- Agent orchestration: image checks -> OCR -> vision analysis -> report -> follow-up chat.
- Markdown report download and basic automated test.

## Important honesty / scope
This project analyses pixels and visible content. A screenshot alone cannot prove hidden runtime behaviour,
whether a button works, the cause of every Windows error, or whether hardware is faulty. The AI report
must distinguish visible evidence from possible explanations. For reliable diagnosis, provide logs,
error text, device model, Windows version, or additional screenshots.

## Requirements
- Windows 10/11, macOS, or Linux.
- Python 3.10–3.12 recommended.
- 8 GB RAM minimum for API mode. Local vision models may need substantially more RAM/VRAM.
- Internet connection for installing packages or using a hosted API.
- For local mode: Ollama installed and a vision model available.
- For OCR: Tesseract OCR installed separately. OCR is optional; AI vision still works without it.

## Setup on Windows (PowerShell)
1. Extract the ZIP.
2. Open PowerShell inside the extracted `ScreenSense_AI` folder.
3. Create a virtual environment:

   `py -3.11 -m venv .venv`

4. Activate it:

   `.\.venv\Scripts\Activate.ps1`

   If PowerShell blocks activation, use Command Prompt and run:
   `.venv\\Scripts\\activate.bat`

5. Install packages:

   `python -m pip install --upgrade pip`

   `pip install -r requirements.txt`

6. Start the app:

   `streamlit run app.py`

7. Browser opens at the local Streamlit address (usually `http://localhost:8501`).

## Configure local AI (Ollama)
1. Install Ollama from https://ollama.com/
2. Start Ollama.
3. In PowerShell, download a vision-capable model, for example:

   `ollama pull qwen2.5vl:7b`

4. Keep the sidebar provider as `Ollama (local)` and model name `qwen2.5vl:7b`.
5. Upload a screenshot and press **Analyse screenshot**.

Model availability, hardware requirements and model names can change. If this model is too large for the laptop,
choose a smaller vision model supported by your Ollama installation. Do not assume every text-only model can
accept images.

## Configure hosted vision API
Select `OpenAI-compatible API` in the sidebar, enter a provider-supported vision model name and API key.
If your provider uses a custom OpenAI-compatible endpoint, enter its base URL. API usage may incur charges.
Never commit API keys to Git or share them in screenshots.

## Optional OCR setup
Install Tesseract OCR for your operating system and ensure `tesseract` is on PATH.
Python package `pytesseract` alone does not install the Tesseract executable.
If Tesseract is unavailable, the app continues and uses the vision model.

## Run tests
`pytest -q`

## Suggested FYP extensions
- Add labelled screenshot dataset and evaluate issue-detection precision/recall.
- Build a domain-specific detector for UI controls using a labelled object-detection dataset.
- Add a user-confirmed knowledge base for Windows/app troubleshooting.
- Add side-by-side annotated screenshot output.
- Add PDF reports, accounts and analysis history.
- Add accessibility checks for contrast, text size and keyboard focus when source/UI metadata is available.

## Is the model trained?
The included approach uses pretrained vision models (for example, a vision model through Ollama) rather than
training a foundation model from scratch. OpenCV checks are deterministic image measurements; OCR is a
pretrained OCR engine. For a research-grade custom model, collect consented, labelled screenshots, define
issue classes, split data into train/validation/test sets, fine-tune an appropriate detector, and report
measured performance. Do not claim a custom model is trained unless you actually train and evaluate it.
