import os

from dotenv import load_dotenv
from google import genai
from pypdf import PdfReader

MODEL = "gemini-3.5-flash-lite"

# Load the API key from the .env file
load_dotenv()
if not os.getenv("GEMINI_API_KEY"):
    raise ValueError("GEMINI_API_KEY not found. Please add it to your .env file.")

# The client reads GEMINI_API_KEY automatically
client = genai.Client()

PROMPTS = {
    "1": (
        "Summarize these engineering lecture notes into clear, structured bullet "
        "points highlighting key definitions, formulas, and core concepts:\n\n"
    ),
    "2": (
        "Create 8 study flashcards (formatted as **Q:** and **A:**) covering the "
        "most important concepts from these notes:\n\n"
    ),
    "3": (
        "Generate 5 multiple-choice practice questions (with 4 options A-D and an "
        "answer key at the bottom) based on these notes:\n\n"
    ),
}


def extract_text(file_path: str) -> str:
    """Read text from a .txt, .md, or .pdf file."""
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Could not find file: {file_path}")

    if file_path.lower().endswith(".pdf"):
        reader = PdfReader(file_path)
        pages = [page.extract_text() or "" for page in reader.pages]
        return "\n".join(pages).strip()

    with open(file_path, "r", encoding="utf-8") as f:
        return f.read().strip()


def generate_study_guide(notes_text: str, mode: str) -> str:
    """Send the notes to Gemini and return the study material."""
    instruction = PROMPTS.get(mode, PROMPTS["1"])
    response = client.models.generate_content(
        model=MODEL,
        contents=instruction + notes_text,
    )
    return response.text


def main():
    print("=== AI Study Notes Summarizer ===")
    file_path = input("Enter path to your notes (.txt, .md, or .pdf): ").strip()

    print("\nChoose output format:")
    print("1. Concise Revision Summary")
    print("2. Q&A Flashcards")
    print("3. Practice MCQs")
    choice = input("Enter choice (1/2/3): ").strip()

    try:
        print("\nReading file...")
        notes = extract_text(file_path)
        if not notes:
            print("No text found. The file is empty or is a scanned PDF.")
            return

        print("Generating study material with Gemini...")
        result = generate_study_guide(notes, choice)

        output_file = "study_guide_output.md"
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(result)

        print(f"\nDone! Saved output to '{output_file}'.\n")
        print("-" * 40)
        print(result)
    except Exception as e:
        print(f"\nError: {e}")


if __name__ == "__main__":
    main()