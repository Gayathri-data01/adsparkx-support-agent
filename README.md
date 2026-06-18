Adsparkx Persona-Adaptive Customer Support Agent

Project Overview

This project is an AI-powered Persona-Adaptive Customer Support Agent built using Python, LangChain, FAISS, and Retrieval-Augmented Generation (RAG).

The support agent intelligently:

- Detects customer persona from incoming messages
- Retrieves relevant support information from a knowledge base
- Generates persona-aware responses in different tones
- Escalates unresolved or sensitive issues to a human support agent
- Produces a structured handoff summary for human agents

The system simulates a real-world customer support workflow and demonstrates practical AI engineering concepts such as:

- Large Language Model (LLM) applications
- Retrieval-Augmented Generation (RAG)
- Workflow orchestration
- Human-in-the-loop AI systems

---

Problem Statement

Traditional customer support bots provide generic responses and fail to adapt to different user types.

For example:

- Technical users need detailed debugging guidance
- Frustrated users need empathetic and reassuring responses
- Business executives need concise impact-focused communication

This project solves that by making support responses persona-aware and context-aware.

---

Features

1. Persona Detection

The system classifies users into one of three personas:

Technical Expert

Characteristics:

- Uses technical terminology
- Asks for logs, APIs, configurations
- Wants root-cause analysis

Example:

«Can you explain API authentication failure and provide logs?»

---

Frustrated User

Characteristics:

- Uses emotional language
- Shows urgency
- Repeated complaints

Example:

«I tried everything and nothing works!»

---

Business Executive

Characteristics:

- Outcome-focused
- Concerned about business impact
- Prefers concise communication

Example:

«How does this issue impact operations and when will it be resolved?»

---

2. Knowledge Base Retrieval (RAG)

The system uses Retrieval-Augmented Generation to retrieve relevant support documents.

Knowledge base contains:

- FAQs
- Support guides
- Policies
- Security manuals
- Troubleshooting documents

Supported file types:

- TXT
- Markdown
- PDF

Documents are:

- Loaded
- Chunked
- Embedded
- Stored in FAISS vector database

---

3. Adaptive Response Generation

Response style changes based on detected persona.

Technical Expert Response

- Detailed explanation
- Root cause analysis
- Step-by-step debugging

Frustrated User Response

- Empathetic
- Simple language
- Reassuring tone

Business Executive Response

- Concise
- Business impact focused
- Resolution-oriented

---

4. Escalation Logic

The system escalates to a human support agent when:

- No relevant documents are found
- Retrieval confidence is low
- Billing or refund issue detected
- Fraud/security issue detected
- Legal issue detected
- Issue cannot be resolved automatically

---

5. Human Handoff Summary

When escalation happens, the system generates a structured summary containing:

- Detected persona
- Issue summary
- Conversation history
- Retrieved documents used
- Actions attempted
- Recommended next steps

Example:

{
  "persona": "Frustrated User",
  "issue": "Billing issue and account hacked",
  "documents_used": [
    "billing_policy.md",
    "security_policy.md"
  ],
  "attempted_steps": [
    "Knowledge base retrieval",
    "AI troubleshooting"
  ],
  "recommendation": "Escalate to human support immediately"
}

---

Tech Stack

Programming Language

- Python 3.11+

Libraries & Frameworks

- LangChain
- FAISS
- HuggingFace Sentence Transformers
- PyPDF
- Streamlit (optional UI)

Embedding Model

- all-MiniLM-L6-v2

Vector Database

- FAISS

---

Project Structure

adsparkx-support-agent/
│
├── app.py
├── build_db.py
├── requirements.txt
├── README.md
│
├── data/
│   ├── account_lock.txt
│   ├── api_authentication.txt
│   ├── billing_policy.md
│   ├── incident_response.md
│   ├── login_issue.txt
│   ├── password_reset_guide.txt
│   ├── payment_failure.txt
│   ├── refund_policy.md
│   ├── security_policy.md
│   ├── subscription_issue.md
│   └── support_manual.pdf
│
├── vectorstore/
│
└── src/
    ├── rag_pipeline.py
    ├── persona_detector.py
    ├── response_generator.py
    ├── escalation.py
    └── handoff.py

---

Architecture Diagram

User Query
   ↓
Persona Detection
   ↓
Knowledge Retrieval (RAG)
   ↓
Adaptive Response Generation
   ↓
Escalation Check
   ↓
Human Handoff Summary

---

Persona Detection Strategy

A rule-based keyword classification system is used.

Keywords:

- Technical: api, logs, token, config, error
- Frustrated: urgent, hacked, wrong, issue, help
- Business: impact, revenue, operations, clients

Future improvement:

- Replace with LLM-based classification for better accuracy

---

RAG Pipeline Design

Step 1 — Document Loading

Documents are loaded from the "data/" directory using:

- TextLoader
- PyPDFLoader

---

Step 2 — Chunking

Documents are split into chunks.

Configuration:

- Chunk size: 500
- Chunk overlap: 100

This improves retrieval quality.

---

Step 3 — Embeddings

Each chunk is converted into embeddings using:

"all-MiniLM-L6-v2"

This transforms text into vector representations.

---

Step 4 — Vector Storage

Embeddings are stored in FAISS.

Benefits:

- Fast similarity search
- Efficient retrieval
- Lightweight local database

---

Step 5 — Retrieval

When a user sends a query:

- Query embedding is generated
- Similar chunks are retrieved
- Top-k relevant chunks are returned

---

Escalation Logic

Escalation triggers:

Sensitive Issues

- Billing disputes
- Fraud detection
- Account hacked
- Legal cases

Retrieval Failure

- No relevant documents found

Low Confidence Retrieval

- Similarity score below threshold

Threshold can be configured.

---

Setup Instructions

Clone Repository

git clone <your-repository-url>
cd adsparkx-support-agent

---

Create Virtual Environment

python -m venv venv

Activate:

Windows:

venv\Scripts\activate

Linux/Mac:

source venv/bin/activate

---

Install Dependencies

pip install -r requirements.txt

---

Build Vector Database

python build_db.py

Expected output:

Vector database created successfully!

---

Run Application

python app.py

---

Example Queries

Technical Expert

Can you explain API authentication failure and provide logs?

---

Frustrated User

I tried everything and nothing works!

---

Business Executive

How does this issue impact operations and revenue?

---

Escalation Case

My billing is wrong and account is hacked

---

Sample Output

- Detected Persona
- Retrieved Sources
- AI Response
- Escalation Status
- Handoff Summary

---

Known Limitations

Current limitations:

- Rule-based persona detection
- Template-based response generation
- CLI interface only
- No real LLM integration

---

Future Improvements

Planned enhancements:

- Integrate GPT / Gemini for richer responses
- Replace CLI with Streamlit UI
- Add conversation memory
- Improve escalation using confidence scoring
- Deploy with FastAPI + cloud hosting

---

Conclusion

This project demonstrates the implementation of an end-to-end AI support system combining:

- Persona detection
- Retrieval-Augmented Generation
- Adaptive response generation
- Human escalation workflows

It showcases practical AI engineering skills relevant for modern customer support automation systems.