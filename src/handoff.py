class HandoffGenerator:
    def generate(
        self,
        persona,
        user_query,
        retrieved_docs,
        conversation_history
    ):
        docs_used = []

        for doc, score in retrieved_docs:
            source = doc.metadata.get("source", "Unknown")
            docs_used.append(source)

        summary = {
            "persona": persona,
            "issue": user_query,
            "conversation_history": conversation_history,
            "documents_used": docs_used,
            "attempted_steps": [
                "Knowledge base retrieval",
                "AI-generated troubleshooting"
            ],
            "recommendation": "Human support should investigate further"
        }

        return summary