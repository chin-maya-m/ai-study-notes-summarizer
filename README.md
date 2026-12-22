# AI Study Notes Summarizer

A Python command-line tool that turns lecture notes (.txt, .md, .pdf) into revision summaries, flashcards and practice MCQs using the Google Gemini API.

## Live app

https://ai-study-notes-summarizer-ba4hdpyvvtjocq3j6htxsa.streamlit.app/

## Features

- Reads .txt, .md and .pdf notes
- Three modes: revision summary, flashcards, practice MCQs
- Saves a clean Markdown study guide

## Setup

1. Clone the repository:
   git clone https://github.com/chin-maya-m/ai-study-notes-summarizer.git
   cd ai-study-notes-summarizer
2. Install the libraries:
   pip install -r requirements.txt
3. Create a .env file and add your Gemini API key:
   GEMINI_API_KEY=your_api_key_here
4. Run the tool:
   python summarizer.py

## Built with

Python, google-genai, python-dotenv, pypdf

