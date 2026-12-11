
import math
from pathlib import Path

from pypdf import PdfReader

from day14.llm_service import (
    create_embedding,
    generate_answer
)


DOCUMENT_FOLDER = Path(__file__).resolve().parent / "documents"

CHUNK_SIZE = 500
CHUNK_OVERLAP = 100
TOP_K = 3
MIN_SCORE = 0.40

knowledge_base = []


def read_document(file_path):
    if file_path.suffix.lower() == ".pdf":
        reader = PdfReader(str(file_path))

        text = ""

        for page in reader.pages:
            text += page.extract_text() or ""

        return text

    return file_path.read_text(encoding="utf-8")


def split_into_chunks(text):
    chunks = []

    start = 0

    while start < len(text):
        end = start + CHUNK_SIZE

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        start += CHUNK_SIZE - CHUNK_OVERLAP

    return chunks


def load_knowledge_base():
    global knowledge_base

    knowledge_base = []

    supported_files = [".txt", ".md", ".pdf"]

    files = [
        file for file in DOCUMENT_FOLDER.iterdir()
        if file.is_file()
        and file.suffix.lower() in supported_files
    ]

    if not files:
        raise RuntimeError("No documents found.")

    for file_path in files:
        document_text = read_document(file_path)

        chunks = split_into_chunks(document_text)

        for chunk in chunks:
            embedding = create_embedding(
                chunk,
                "RETRIEVAL_DOCUMENT"
            )

            knowledge_base.append({
                "source": file_path.name,
                "text": chunk,
                "embedding": embedding
            })

    print("Documents loaded:", len(files))
    print("Total chunks:", len(knowledge_base))


def cosine_similarity(vector1, vector2):
    dot_product = sum(
        a * b for a, b in zip(vector1, vector2)
    )

    magnitude1 = math.sqrt(sum(a * a for a in vector1))
    magnitude2 = math.sqrt(sum(b * b for b in vector2))

    if magnitude1 == 0 or magnitude2 == 0:
        return 0

    return dot_product / (magnitude1 * magnitude2)


def retrieve_documents(question):
    question_embedding = create_embedding(
        question,
        "RETRIEVAL_QUERY"
    )

    results = []

    for document in knowledge_base:
        score = cosine_similarity(
            question_embedding,
            document["embedding"]
        )

        results.append({
            "source": document["source"],
            "text": document["text"],
            "score": score
        })

    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    top_results = results[:TOP_K]

    if not top_results or top_results[0]["score"] < MIN_SCORE:
        return []

    return top_results


def answer_question(question):
    matching_chunks = retrieve_documents(question)

    if not matching_chunks:
        return {
            "answer": "Not found in the provided documents.",
            "sources": []
        }

    answer = generate_answer(
        question,
        matching_chunks
    )

    sources = list(dict.fromkeys(
        chunk["source"] for chunk in matching_chunks
    ))

    return {
        "answer": answer,
        "sources": sources
    }
