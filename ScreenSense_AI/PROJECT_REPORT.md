# ScreenSense AI — Project Overview

## Problem statement
Users often struggle to understand unfamiliar laptop/application screens, interpret visible errors, identify
missing information, and decide what to do next. ScreenSense AI provides screenshot-grounded explanations
and actionable recommendations.

## Aim
Develop an AI assistant that accepts screenshots, extracts visible text, analyses screen content with a
pretrained vision-language model, and answers follow-up questions with clear evidence and limitations.

## Objectives
1. Accept common screenshot formats.
2. Extract readable text using OCR where available.
3. Run image-level checks using OpenCV.
4. Use a pretrained vision-language model to describe visible screen content.
5. Identify likely visible issues and clearly label uncertainty.
6. Suggest safe, ordered next steps.
7. Answer follow-up questions grounded in the report and screenshot.

## Architecture
User -> Streamlit UI -> ScreenSense Agent -> {OpenCV checks, OCR, Vision Client}
-> Vision-language model -> Structured report -> Screenshot Q&A.

## Functional requirements
- Upload screenshot.
- Select analysis category.
- Add optional context.
- Configure local or hosted model.
- Display analysis report and technical checks.
- Ask follow-up questions.
- Download report.

## Non-functional requirements
- Clear user interface.
- Explain uncertainty and avoid fabricated diagnosis.
- Keep API keys out of source control.
- Handle unavailable model/OCR gracefully.
- Provide reasonable timeouts and actionable error messages.

## Limitations
A static image cannot establish hidden application state or verify hardware/software behaviour.
The quality of results depends on screenshot clarity, model capability, prompt adherence and context.
Local inference speed depends on hardware and model size.

## Evaluation plan
Create a manually labelled test set of screenshots. For each screenshot, record expected visible elements,
known visible issues and acceptable recommendations. Have reviewers score:
- Correct screen identification.
- Precision of reported visible issues.
- Recall of known visible issues.
- Helpfulness and safety of recommendations.
- Faithfulness of Q&A to screenshot evidence.

Report actual measured results; do not invent accuracy percentages.
