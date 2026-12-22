import os
import tempfile

import streamlit as st
from dotenv import load_dotenv
from google import genai
from pypdf import PdfReader

MODEL = "gemini-3.5-flash-lite"

load_dotenv()

PROMPTS = {
    "Revision Summary": (
        "Summarize these engineering lecture notes into clear, structured bullet "
        "points highlighting key definitions, formulas, and core concepts:\n\n"
    ),
    "Flashcards": (
        "Create 8 study flashcards (formatted as **Q:** and **A:**) covering the "
        "most important concepts from these notes:\n\n"
    ),
    "Practice MCQs": (
        "Generate 5 multiple-choice practice questions (with 4 options A-D and an "
        "answer key at the bottom) based on these notes:\n\n"
    ),
}


def read_notes(uploaded_file) -> str:
    """Read text from an uploaded .txt, .md, or .pdf file."""
    if uploaded_file.name.lower().endswith(".pdf"):
        reader = PdfReader(uploaded_file)
        pages = [page.extract_text() or "" for page in reader.pages]
        return "\n".join(pages).strip()
    return uploaded_file.read().decode("utf-8").strip()


def generate(notes: str, mode: str) -> str:
    client = genai.Client()
    response = client.models.generate_content(
        model=MODEL,
        contents=PROMPTS[mode] + notes,
    )
    return response.text


st.set_page_config(page_title="AI Study Notes Summarizer", page_icon="📚")
st.title("📚 AI Study Notes Summarizer")
st.write("Upload your lecture notes and get a summary, flashcards or practice MCQs.")

if not os.getenv("GEMINI_API_KEY"):
    st.error("GEMINI_API_KEY not found. Add it to your .env file.")
    st.stop()

uploaded = st.file_uploader("Upload notes", type=["txt", "md", "pdf"])
mode = st.radio("Choose output", list(PROMPTS.keys()))

if st.button("Generate"):
    if uploaded is None:
        st.warning("Please upload a file first.")
    else:
        try:
            notes = read_notes(uploaded)
            if not notes:
                st.warning("No text found. The file is empty or is a scanned PDF.")
            else:
                with st.spinner("Generating with Gemini..."):
                    result = generate(notes, mode)
                st.markdown(result)
                st.download_button(
                    "Download as Markdown",
                    result,
                    file_name="study_guide_output.md",
                )
        except Exception as e:
            st.error(f"Error: {e}")