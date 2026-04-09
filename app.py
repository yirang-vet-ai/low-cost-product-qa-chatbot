
'''
All Rights Reserved
Copyright (c) 2026 Yirang Jung. All rights reserved.
'''



import base64
from pathlib import Path

import streamlit as st
from openai import OpenAI


st.set_page_config(
    page_title="Product Q&A Chatbot",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="collapsed"
)

MODEL_NAME = "gpt-4o-mini"
MAX_OUTPUT_TOKENS = 220


@st.cache_data(show_spinner=False)
def image_to_base64(image_path: str) -> str:
    path = Path(image_path)
    if not path.exists():
        return ""
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")


@st.cache_resource(show_spinner=False)
def get_openai_client():
    return OpenAI()


def find_existing_image(candidates: list[str]) -> str:
    for file_name in candidates:
        if Path(file_name).exists():
            return file_name
    return ""


def init_session_state() -> None:
    defaults = {
        "selected_example": "",
        "question_input_area": "",
        "last_question": "",
        "last_answer": "",
        "request_count": 0,
        "error_message": "",
        "history": [],
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def clear_current_input() -> None:
    st.session_state["selected_example"] = ""
    st.session_state["question_input_area"] = ""
    st.session_state["error_message"] = ""


def reset_all() -> None:
    st.session_state["selected_example"] = ""
    st.session_state["question_input_area"] = ""
    st.session_state["last_question"] = ""
    st.session_state["last_answer"] = ""
    st.session_state["error_message"] = ""
    st.session_state["history"] = []
    st.session_state["request_count"] = 0


def set_example_question(question: str) -> None:
    st.session_state["selected_example"] = question
    st.session_state["question_input_area"] = question
    st.session_state["error_message"] = ""


def ask_product_qa(question: str) -> str:
    client = get_openai_client()

    response = client.responses.create(
        model=MODEL_NAME,
        instructions=(
            "You are a product assistant. "
            "Answer in Korean. "
            "Use this format only: "
            "핵심 답변 / 이유 / 추천 포인트. "
            "Keep it concise and practical."
        ),
        input=question,
        max_output_tokens=MAX_OUTPUT_TOKENS,
    )

    answer = response.output_text

    if answer and answer.strip():
        return answer.strip()

    return "답변을 생성하지 못했습니다."


init_session_state()

background_image = find_existing_image(
    [
        "assets/background.png",
        "assets/background.jpg",
        "assets/bg.png",
        "assets/bg.jpg",
        "assets/chatbot_cover.png",
    ]
)

cover_image = find_existing_image(
    [
        "assets/chatbot_cover.png",
        "assets/cover.png",
        "assets/cover.jpg",
    ]
)

bg_base64 = image_to_base64(background_image) if background_image else ""

page_background_css = ""
if bg_base64:
    page_background_css = f"""
    .stApp {{
        background-image:
            linear-gradient(rgba(255,255,255,0.05), rgba(255,255,255,0.05)),
            url("data:image/png;base64,{bg_base64}");
        background-size: cover;
        background-position: center center;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }}
    """
else:
    page_background_css = """
    .stApp {
        background:
            linear-gradient(135deg, #f8fbff 0%, #eef7ff 45%, #fdfdff 100%);
        background-attachment: fixed;
    }
    """

st.markdown(
    f"""
    <style>
    {page_background_css}

    html, body, [class*="css"] {{
        font-family: "Segoe UI", "Malgun Gothic", sans-serif;
        color: #1f2937;
    }}

    .block-container {{
        max-width: 1200px;
        padding-top: 1.2rem;
        padding-bottom: 2rem;
    }}

    .main-title {{
        font-size: 2.3rem;
        font-weight: 800;
        color: #123456;
        margin-bottom: 0.2rem;
        text-align: center;
    }}

    .sub-title {{
        font-size: 1rem;
        color: #374151;
        text-align: center;
        margin-bottom: 1.3rem;
        font-weight: 600;
    }}

    .glass-card {{
        background: rgba(255, 255, 255, 0.88);
        border: 1px solid rgba(255, 255, 255, 0.90);
        border-radius: 22px;
        padding: 20px 22px;
        box-shadow: 0 10px 30px rgba(31, 41, 55, 0.12);
        backdrop-filter: blur(8px);
        -webkit-backdrop-filter: blur(8px);
        margin-bottom: 16px;
    }}

    .step-card {{
        background: rgba(255, 255, 255, 0.90);
        border-left: 7px solid #6aa9ff;
        border-radius: 22px;
        padding: 18px 20px;
        box-shadow: 0 10px 30px rgba(31, 41, 55, 0.10);
        backdrop-filter: blur(8px);
        -webkit-backdrop-filter: blur(8px);
        margin-bottom: 16px;
    }}

    .guide-card {{
        background: rgba(255, 255, 255, 0.92);
        border-radius: 22px;
        padding: 18px 20px;
        box-shadow: 0 10px 30px rgba(31, 41, 55, 0.08);
        border: 1px solid rgba(255,255,255,0.85);
        margin-top: 12px;
    }}

    .metric-card {{
        background: rgba(255, 255, 255, 0.90);
        border: 1px solid rgba(255,255,255,0.88);
        border-radius: 20px;
        padding: 16px;
        text-align: center;
        box-shadow: 0 8px 24px rgba(31, 41, 55, 0.08);
        backdrop-filter: blur(6px);
        -webkit-backdrop-filter: blur(6px);
    }}

    .metric-label {{
        font-size: 0.92rem;
        color: #4b5563;
        margin-bottom: 8px;
        font-weight: 700;
    }}

    .metric-value {{
        font-size: 1.5rem;
        font-weight: 800;
        color: #0f4c81;
    }}

    .step-title {{
        font-size: 1.18rem;
        font-weight: 800;
        color: #134074;
        margin-bottom: 0.3rem;
    }}

    .step-desc {{
        color: #374151;
        font-size: 0.96rem;
        margin-bottom: 0.75rem;
        font-weight: 500;
    }}

    .answer-box {{
        background: rgba(255,255,255,0.96);
        border: 1px solid #cfe3ff;
        border-radius: 18px;
        padding: 18px;
        color: #111827;
        line-height: 1.8;
        box-shadow: 0 8px 24px rgba(31, 41, 55, 0.08);
        white-space: pre-wrap;
        font-weight: 500;
    }}

    .notice-box {{
        background: rgba(255, 248, 220, 0.96);
        border: 1px solid #f6d365;
        color: #7c5a00;
        border-radius: 14px;
        padding: 12px 14px;
        margin-top: 8px;
        margin-bottom: 8px;
        font-size: 0.93rem;
    }}

    div[data-baseweb="input"] > div {{
        background-color: rgba(255,255,255,0.97) !important;
        border-radius: 14px !important;
        border: 1px solid #cbd5e1 !important;
    }}

    div[data-baseweb="textarea"] > div {{
        background-color: rgba(255,255,255,0.98) !important;
        border-radius: 14px !important;
        border: 1px solid #cbd5e1 !important;
    }}

    textarea {{
        background-color: rgba(255,255,255,0.98) !important;
        color: #111827 !important;
        -webkit-text-fill-color: #111827 !important;
        caret-color: #111827 !important;
        font-size: 1rem !important;
        font-weight: 600 !important;
    }}

    input {{
        color: #111827 !important;
        -webkit-text-fill-color: #111827 !important;
        caret-color: #111827 !important;
        font-size: 1rem !important;
        font-weight: 600 !important;
    }}

    textarea::placeholder, input::placeholder {{
        color: #6b7280 !important;
        -webkit-text-fill-color: #6b7280 !important;
        opacity: 1 !important;
    }}

    .stButton > button {{
        width: 100%;
        border-radius: 14px;
        border: none;
        padding: 0.68rem 1rem;
        font-weight: 700;
        background: linear-gradient(90deg, #74b9ff 0%, #6c8cff 100%);
        color: white;
        box-shadow: 0 8px 20px rgba(108, 140, 255, 0.25);
    }}

    .stButton > button:hover {{
        background: linear-gradient(90deg, #5ca9ff 0%, #5a7cff 100%);
        color: white;
    }}

    .small-muted {{
        color: #4b5563;
        font-size: 0.90rem;
        font-weight: 600;
    }}

    .history-title {{
        font-weight: 800;
        color: #134074;
        margin-bottom: 8px;
    }}

    hr {{
        border: none;
        border-top: 1px solid rgba(148, 163, 184, 0.35);
        margin: 12px 0;
    }}
    </style>
    """,
    unsafe_allow_html=True,
)

if cover_image:
    st.image(cover_image, use_container_width=True)

st.markdown('<div class="main-title">Product Q&A Chatbot</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="sub-title">Ask product questions and get concise, practical answers in a single-page dashboard.</div>',
    unsafe_allow_html=True,
)

metric_col1, metric_col2, metric_col3 = st.columns(3)

with metric_col1:
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">Current Model</div>
            <div class="metric-value">{MODEL_NAME}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with metric_col2:
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">Session Questions</div>
            <div class="metric-value">{st.session_state['request_count']}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with metric_col3:
    history_count = len(st.session_state["history"])
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">Saved History</div>
            <div class="metric-value">{history_count}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown(
    """
    <div class="step-card">
        <div class="step-title">STEP 1. Example Questions</div>
        <div class="step-desc">
            Click one of the example buttons to auto-fill the question box below.
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

example_col1, example_col2, example_col3 = st.columns(3)

with example_col1:
    if st.button("Battery life?"):
        set_example_question("Is this smartphone good for all-day battery use?")
        st.rerun()

with example_col2:
    if st.button("Good for gaming?"):
        set_example_question("Is this laptop suitable for gaming? Please answer briefly.")
        st.rerun()

with example_col3:
    if st.button("Good for beginners?"):
        set_example_question("Is this product suitable for beginners?")
        st.rerun()

st.markdown(
    """
    <div class="step-card">
        <div class="step-title">STEP 2. Enter Your Question</div>
        <div class="step-desc">
            Short, clear questions reduce token usage and cost while keeping answer quality practical.
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown('<div class="glass-card">', unsafe_allow_html=True)

st.text_area(
    "Product question input",
    height=140,
    placeholder="Example: Recommend a laptop under $1,500 for documents and light video editing.",
    key="question_input_area",
    label_visibility="collapsed",
)

button_col1, button_col2, button_col3 = st.columns([1.3, 1.3, 1.0])
with button_col1:
    generate_clicked = st.button("Generate Answer")
with button_col2:
    clear_clicked = st.button("Clear Input")
with button_col3:
    reset_clicked = st.button("Reset All")

st.markdown(
    '<div class="small-muted">Tip: Short prompts cost less. Keep only the most important conditions.</div>',
    unsafe_allow_html=True,
)

st.markdown("</div>", unsafe_allow_html=True)

if clear_clicked:
    clear_current_input()
    st.rerun()
if reset_clicked:
    reset_all()
    st.rerun()

st.markdown(
    """
    <div class="step-card">
        <div class="step-title">STEP 3. Generate Answer</div>
        <div class="step-desc">
            The API is called only when you click the button. Repeated clicks increase usage.
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

if generate_clicked:
    cleaned_question = st.session_state["question_input_area"].strip()
    if not cleaned_question:
        st.session_state["error_message"] = "The question box is empty. Please enter a question first."
        st.session_state["last_answer"] = ""
    else:
        st.session_state["error_message"] = ""
        st.session_state["last_question"] = cleaned_question
        try:
            with st.spinner("Generating answer..."):
                answer = ask_product_qa(cleaned_question)
            st.session_state["last_answer"] = answer
            st.session_state["request_count"] += 1
            st.session_state["history"].insert(0, {"question": cleaned_question, "answer": answer})
            st.session_state["history"] = st.session_state["history"][:5]
        except Exception as e:
            st.session_state["last_answer"] = ""
            st.session_state["error_message"] = f"API error: {e}"

if st.session_state["error_message"]:
    st.error(st.session_state["error_message"])

st.markdown(
    """
    <div class="step-card">
        <div class="step-title">STEP 4. Review the Result</div>
        <div class="step-desc">
            Check the generated answer and the recent question history.
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

left_col, right_col = st.columns([1.5, 1.0])
with left_col:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown("### Generated Answer")
    if st.session_state["last_question"]:
        st.markdown("**Question**")
        st.markdown(f'<div class="answer-box">{st.session_state["last_question"]}</div>', unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)
    if st.session_state["last_answer"]:
        st.markdown("**Answer**")
        st.markdown(f'<div class="answer-box">{st.session_state["last_answer"]}</div>', unsafe_allow_html=True)
    else:
        st.info("No answer yet. Enter a question and click Generate Answer.")
    st.markdown("</div>", unsafe_allow_html=True)

with right_col:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown('<div class="history-title">Recent Questions</div>', unsafe_allow_html=True)
    if st.session_state["history"]:
        for i, item in enumerate(st.session_state["history"], start=1):
            st.markdown(f"**{i}. Question**")
            st.write(item["question"])
            st.markdown("**Preview**")
            preview = item["answer"][:120] + ("..." if len(item["answer"]) > 120 else "")
            st.write(preview)
            if i < len(st.session_state["history"]):
                st.markdown("<hr>", unsafe_allow_html=True)
    else:
        st.write("No saved history yet.")
    st.markdown(
        """
        <div class="notice-box">
            Cost tip: Shorter prompts, shorter outputs, and a lower-cost model reduce usage most effectively.
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown("</div>", unsafe_allow_html=True)

st.markdown(
    """
    <div class="guide-card">
        <div class="step-title">How to Use</div>
        <div class="step-desc">Follow this order for the most stable experience.</div>
        <div style="line-height:1.8; color:#374151; font-weight:600;">
            1. Click an example button or type your own question.<br>
            2. Keep the prompt short and focused.<br>
            3. Click Generate Answer to get the response.<br>
            4. Add one or two extra conditions only if you need a better answer.<br>
            5. If the UI looks stale, press Ctrl + F5 in the browser.
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="guide-card">
        <div class="step-title">Run Guide</div>
        <div style="line-height:1.8; color:#374151; font-weight:600;">
            - Run locally with: python -m streamlit run app.py<br>
            - Use OPENAI_API_KEY as an environment variable<br>
            - Use Ctrl + F5 if CSS is not refreshed<br>
            - Make sure the correct virtual environment is active in VS Code
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)
