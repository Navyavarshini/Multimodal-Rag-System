from transformers import pipeline


class Generator:

    def __init__(self):

        self.generator = pipeline(
            "text-generation",
            model="gpt2"
        )

    def generate_answer(self, query, context_items):

        context_parts = []

        for item in context_items:

            content = item.get("content", "")
            content_type = item.get("content_type", "")
            page = item.get("page_number", "")
            doc=item.get("document_id", "")
            if content_type == "image":
                context_parts.append(
                    f"[Image from {doc} page {page}:{content}]"
                )

            elif content_type == "table":
                context_parts.append(
                    f"[Table from {doc} page{page}]\n{content}"
                )

            else:
                context_parts.append(content)

        # limit context
        context = "\n\n".join(context_parts[:3])
        context = context[:1500]

        if context.strip() == "":
            context = "No relevant context found."

        prompt = f"""
You are an AI assistant answering questions from research documents.

Use the provided context to answer the question clearly.

If an image is referenced, describe what the diagram or figure shows.
If a table is referenced, summarize the key information.

Context:
{context}

Question:
{query}

Provide a short factual answer in 2-3 sentences.
Answer:
"""

        result = self.generator(
            prompt,
            max_new_tokens=60,
            do_sample=True,
            temperature=0.7,
            top_p=0.9,
            repetition_penalty=1.2,
            no_repeat_ngram_size=3
        )

        text = result[0]["generated_text"]
        text = text.split("Answer:")[-1].strip()

        # remove repeated numbers or noisy lines
        lines = text.split("\n")
        clean_lines = []

        for line in lines:
            if len(line.strip()) > 3 and not line.strip().isdigit():
                clean_lines.append(line)

        text = "\n".join(clean_lines[:6])
        return text