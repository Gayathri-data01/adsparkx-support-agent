from src.rag_pipeline import RAGPipeline
from src.persona_detector import PersonaDetector
from src.response_generator import ResponseGenerator
from src.escalation import EscalationManager
from src.handoff import HandoffGenerator


def main():
    rag = RAGPipeline()
    persona_detector = PersonaDetector()
    response_generator = ResponseGenerator()
    escalation_manager = EscalationManager()
    handoff_generator = HandoffGenerator()

    # Load vector database
    rag.db = rag.db = rag.db = None

    conversation_history = []

    print("=" * 60)
    print("Adsparkx Persona-Adaptive Support Agent")
    print("Type 'exit' to quit")
    print("=" * 60)

    while True:
        query = input("\nUser: ")

        if query.lower() == "exit":
            break

        conversation_history.append(f"User: {query}")

        # Step 1: Detect persona
        persona = persona_detector.detect(query)
        print(f"\nDetected Persona: {persona}")

        # Step 2: Retrieve docs
        retrieved_docs = rag.retrieve(query)

        print("\nRetrieved Sources:")
        for doc, score in retrieved_docs:
            source = doc.metadata.get("source", "Unknown")
            print(f"- {source} | score={score:.4f}")

        # Step 3: Generate response
        response = response_generator.generate(
            persona,
            query,
            retrieved_docs
        )

        print("\nAI Response:")
        print(response)

        conversation_history.append(f"AI: {response}")

        # Step 4: Check escalation
        escalate, reason = escalation_manager.should_escalate(
            query,
            retrieved_docs
        )

        if escalate:
            print("\nESCALATION REQUIRED")
            print(f"Reason: {reason}")

            summary = handoff_generator.generate(
                persona,
                query,
                retrieved_docs,
                conversation_history
            )

            print("\nHandoff Summary:")
            print(summary)


if __name__ == "__main__":
    main()