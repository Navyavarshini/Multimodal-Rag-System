from src.retrieval.retriever import Retriever

retriever = Retriever()

# question → expected document
test_cases = [
    ("What does the attention diagram show?", "research_paper.pdf"),
    ("What architecture replaces recurrent networks?", "research_paper.pdf"),
    ("What is the Transformer model?", "research_paper.pdf"),
    ("What does the encoder consist of?", "research_paper.pdf"),
]

hits = 0
mrr_total = 0

for question, expected_doc in test_cases:

    print("\nQUESTION:", question)

    results = retriever.retrieve(question, top_k=5)

    rank = None

    for i, r in enumerate(results):

        print(
            f"Source: {r['document_id']} | "
            f"Page: {r['page_number']} | "
            f"Type: {r['content_type']}"
        )

        print("Snippet:", r["content"][:120])
        print()

        if r["document_id"] == expected_doc and rank is None:
            rank = i + 1

    if rank:
        hits += 1
        mrr_total += 1 / rank

hit_rate = hits / len(test_cases)
mrr = mrr_total / len(test_cases)

print("\n==== Evaluation Metrics ====")
print("Hit Rate:", hit_rate)
print("MRR:", mrr)