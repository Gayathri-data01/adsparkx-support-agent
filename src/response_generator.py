class ResponseGenerator:
    def generate(self, persona, query, retrieved_docs):
        context = "\n".join(
            [doc.page_content for doc, score in retrieved_docs]
        )

        if not context:
            return "No relevant information found."

        if persona == "Technical Expert":
            return f"""
Technical Analysis:
Based on documentation:

{context}

Possible root cause:
- Configuration issue
- Authentication mismatch
- Invalid credentials

Recommended debugging:
1. Check logs
2. Validate configs
3. Retry API call
"""

        elif persona == "Frustrated User":
            return f"""
I understand this is frustrating, and I’m sorry you're facing this issue.

Here’s what can help:
{context}

Please try these steps once more. If it still fails, I will escalate this immediately.
"""

        elif persona == "Business Executive":
            return f"""
Issue Summary:
{query}

Business Impact:
This may affect operations and service availability.

Recommended Action:
{context}

Estimated resolution depends on issue severity.
"""

        else:
            return context