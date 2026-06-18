class EscalationManager:
    def should_escalate(self, query, retrieved_docs):
        query_lower = query.lower()

        sensitive_keywords = [
            "billing",
            "refund",
            "legal",
            "lawsuit",
            "hack",
            "account blocked",
            "fraud"
        ]

        # Case 1: Sensitive issues
        for word in sensitive_keywords:
            if word in query_lower:
                return True, "Sensitive issue detected"

        # Case 2: No documents retrieved
        if not retrieved_docs:
            return True, "No relevant documents found"

        # Case 3: Low confidence retrieval
        top_score = retrieved_docs[0][1]

        if top_score > 1.5:
            return True, "Low retrieval confidence"

        return False, "No escalation needed"