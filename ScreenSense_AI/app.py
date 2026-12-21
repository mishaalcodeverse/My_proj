
import streamlit as st
from PIL import Image
from screensense.agent import ScreenSenseAgent
from screensense.config import Settings

st.set_page_config(page_title="ScreenSense AI", page_icon="🖥️", layout="wide")

st.markdown("""
<style>

.stApp {
    background:
        radial-gradient(ellipse at top left, #20245A, transparent 40%),
        radial-gradient(ellipse at bottom right, #30104F, transparent 40%),
        linear-gradient(135deg, #080D20, #11152E);
    color: #F5F3FF;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #10162F, #1B1235);
    border-right: 1px solid #6650B8;
}

h1, h2, h3 {
    color: #DCCBFF !important;
}

p, label {
    color: #D5D7F5 !important;
}

h1 {
    text-shadow: 0 0 15px #8055FF;
}

.stButton > button {
    background: linear-gradient(100deg, #713CE5, #2869E8);
    color: white !important;
    border: 1px solid #987AFF;
    border-radius: 12px;
    font-weight: bold;
    box-shadow: 0 0 12px #6945DD55;
    transition: 0.3s;
}

.stButton > button:hover {
    background: linear-gradient(100deg, #945EFF, #398AFF);
    box-shadow: 0 0 20px #8055FF;
    transform: translateY(-2px);
}

[data-testid="stFileUploader"] {
    background: #171D3B;
    border: 2px dashed #8665FF;
    border-radius: 15px;
    padding: 15px;
}

[data-testid="stTextInput"] input,
[data-testid="stTextArea"] textarea {
    background: #191F3D !important;
    color: white !important;
    border: 1px solid #6255B5 !important;
    border-radius: 10px !important;
}

[data-baseweb="select"] > div {
    background: #191F3D;
    border: 1px solid #6255B5;
    border-radius: 10px;
}

[data-testid="stChatMessage"] {
    background: #1D2145;
    border: 1px solid #5545A0;
    border-radius: 14px;
}

[data-testid="stExpander"] {
    background: #171D3B;
    border: 1px solid #6255B5;
    border-radius: 12px;
}

hr {
    border-color: #51458C;
}

::-webkit-scrollbar {
    width: 8px;
}

::-webkit-scrollbar-thumb {
    background: linear-gradient(#8955FF, #2878E8);
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)


st.title("🖥️ ScreenSense AI")
st.caption("AI-powered screenshot understanding, visible issue detection and improvement assistant")


# SIDEBAR SETTINGS
with st.sidebar:
    st.header("Analysis settings")

    provider = st.selectbox(
        "AI provider",
        ["Ollama (local)", "OpenAI-compatible API"]
    )

    model = st.text_input(
        "Model name",
        value="qwen2.5vl:3b" if provider.startswith("Ollama") else "gpt-4o-mini"
    )

    ollama_url = st.text_input(
        "Ollama URL",
        value="http://localhost:11434"
    )

    api_key = st.text_input(
        "API key (if using API)",
        type="password"
    )

    api_base = st.text_input(
        "API base URL (optional)",
        value=""
    )

    st.info(
        "Local mode needs Ollama installed and a vision model downloaded. API mode needs a valid provider key."
    )


# SCREENSHOT UPLOAD
uploaded = st.file_uploader(
    "Upload a laptop / application screenshot",
    type=["png", "jpg", "jpeg", "webp"]
)

analysis_type = st.selectbox(
    "What should AI focus on?",
    [
        "General screen understanding",
        "Windows / laptop settings",
        "Software application",
        "Website / UI design",
        "Programming / IDE error",
        "Accessibility and usability"
    ]
)

extra_context = st.text_area(
    "Optional context",
    placeholder="Example: This is my Windows network settings screen. I want to configure Wi-Fi."
)

run = st.button(
    "🔍 Analyse screenshot",
    type="primary",
    disabled=uploaded is None
)


# IMAGE ANALYSIS
if uploaded is not None:

    image = Image.open(uploaded).convert("RGB")

    left, right = st.columns([1, 1])

    with left:
        st.subheader("Uploaded screenshot")
        st.image(image, width="stretch")

    if run:

        try:
            settings = Settings(
                provider="ollama" if provider.startswith("Ollama") else "openai",
                model=model.strip(),
                ollama_url=ollama_url.strip(),
                api_key=api_key.strip(),
                api_base=api_base.strip()
            )

            agent = ScreenSenseAgent(settings)

            with st.spinner("AI agent is inspecting the screenshot..."):

                result = agent.analyze(
                    image,
                    analysis_type,
                    extra_context
                )

            st.session_state["last_result"] = result
            st.session_state["last_image"] = image
            st.session_state["agent_settings"] = settings

        except Exception as e:
            st.error(f"Analysis failed: {str(e)}")


# ANALYSIS REPORT
if "last_result" in st.session_state:

    result = st.session_state["last_result"]

    st.divider()
    st.subheader("Analysis report")

    if result.get("error"):
        st.error(result["error"])

    st.markdown(result.get("report", "No report returned."))

    with st.expander("Technical checks (OCR and image heuristics)"):

        st.write("**Extracted visible text**")

        st.text(
            result.get("ocr_text")
            or "No OCR text extracted. Install Tesseract to enable OCR."
        )

        st.write("**Image checks**")

        st.json(result.get("checks", {}))

    st.download_button(
        "Download analysis report",
        result.get("report", ""),
        file_name="screensense_report.md",
        width="stretch"
    )

    st.divider()
    st.subheader("💬 Ask questions about this screenshot")

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    for msg in st.session_state.chat_history:

        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    question = st.chat_input("Ask about the uploaded screen...")

    if question:

        st.session_state.chat_history.append(
            {"role": "user", "content": question}
        )

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):

            with st.spinner("Thinking..."):

                try:
                    answer = ScreenSenseAgent(
                        st.session_state["agent_settings"]
                    ).ask(
                        st.session_state["last_image"],
                        result,
                        question
                    )

                except Exception as e:
                    answer = f"Chat error: {str(e)}"

            st.markdown(answer)

        st.session_state.chat_history.append(
            {"role": "assistant", "content": answer}
        )


st.divider()

st.caption(
    "ScreenSense AI provides visual guidance, not guaranteed diagnosis. "
    "It cannot verify hidden application behaviour from a static screenshot alone."
)
