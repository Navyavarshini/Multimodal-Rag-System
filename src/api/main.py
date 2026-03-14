from fastapi import FastAPI
from pydantic import BaseModel
import json
from datetime import datetime

from src.retrieval.retriever import Retriever
from src.generation.generator import Generator

app = FastAPI()

# Initialize components
retriever = Retriever()
generator = Generator()


class QueryRequest(BaseModel):
    query: str


@app.post("/query")
def query_rag(request: QueryRequest):

    query = request.query

    # Step 1: Retrieve context
    results = retriever.retrieve(query, top_k=5)

    # Step 2: Generate answer
    answer = generator.generate_answer(query, results)

    # Step 3: Build sources list
    sources = []
    for r in results:
        sources.append({
            "document_id": r["document_id"],
            "page_number": r["page_number"],
            "content_type": r["content_type"],
            "snippet": r["content"][:200]
        })

    # STEP 4: LOG QUERY
    log_entry = {
        "timestamp": datetime.now().isoformat(),
        "query": query,
        "num_sources": len(results)
    }

    with open("route_log.jsonl", "a") as f:
        f.write(json.dumps(log_entry) + "\n")

    return {
        "answer": answer,
        "sources": sources
    }