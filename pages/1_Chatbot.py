from pathlib import Path

import streamlit as st
from google import genai
from pypdf import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

DOCS = Path(__file__).parent.parent / "docs"
# If one model is busy or over its limit, the next one is tried
MODELS = ["gemini-3.8-flash", "gemini-3.5-flash-lite", "gemini-3.1-flash-lite"]

RULES = """You are an agriculture assistant. Answer only from the SOURCES below,
in simple language. If they do not answer the question, say you do not know.
Never give chemical names, doses or mixing amounts. For chemical treatment,
tell the user to ask a Krishi Vigyan Kendra or agriculture officer."""


@st.cache_data
def load_chunks():
    chunks = []
    for path in sorted(DOCS.glob("*")):
        if path.name == "sources.txt" or path.suffix.lower() not in (".pdf", ".txt"):
            continue
        if path.suffix.lower() == ".pdf":
            text = " ".join(page.extract_text() or "" for page in PdfReader(path).pages)
        else:
            text = path.read_text(encoding="utf-8", errors="ignore")
        words = text.split()
        for i in range(0, len(words), 150):
            chunks.append((path.name, " ".join(words[i:i + 200])))
    return chunks


def search(question, chunks, k=4):
    vec = TfidfVectorizer(stop_words="english")
    matrix = vec.fit_transform([text for _, text in chunks])
    scores = cosine_similarity(vec.transform([question]), matrix)[0]
    return [chunks[i] for i in scores.argsort()[::-1][:k] if scores[i] > 0]


def ask(prompt):
    client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])
    last_error = None
    for model in MODELS:
        try:
            return client.models.generate_content(model=model, contents=prompt).text
        except Exception as error:
            last_error = error
    raise last_error


st.title("💬 Agriculture Chatbot")

chunks = load_chunks()
if not chunks:
    st.warning("Add PDF or TXT files to the docs folder.")
    st.stop()

question = st.chat_input("Ask about your crop")
if question:
    st.chat_message("user").write(question)
    found = search(question, chunks)
    if not found:
        st.chat_message("assistant").write("I could not find this in my documents.")
        st.stop()

    context = "\n\n".join(f"[{name}]\n{text}" for name, text in found)
    try:
        with st.spinner("Thinking..."):
            answer = ask(f"{RULES}\n\nSOURCES:\n{context}\n\nQUESTION: {question}")
    except Exception as error:
        st.error(f"Could not get an answer. Try again in a minute. ({error})")
        st.stop()

    with st.chat_message("assistant"):
        st.write(answer)
        st.caption("Documents searched: " + ", ".join(sorted({n for n, _ in found})))