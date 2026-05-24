#  Enterprise RAG Platform

An enterprise-level modular AI RAG (Retrieval-Augmented Generation) platform built using:

- Streamlit
- LangChain
- Groq LLM
- FAISS Vector Database
- Hybrid Retrieval
- Modular Architecture
- Streaming Responses

---

#  Features

##  AI Chatbot
- Conversational AI assistant
- Memory-enabled chat
- Streaming responses

##  RAG Pipeline
- PDF document upload
- Semantic search
- Context-aware answers

##  Hybrid Retrieval
Supports:
- Vector Search (FAISS)
- Keyword Search (BM25)

Improves:
- retrieval accuracy
- context relevance
- factual grounding

##  Enterprise Architecture
Modular clean architecture with:
- service layer
- retrieval layer
- LLM layer
- UI layer

##  Streaming Responses
Real-time token streaming using:

```python
st.write_stream()

Provides:

typing effect
better UX
lower perceived latency
 Project Architecture
project/
│
├── app.py
│
├── ui/
│   ├── sidebar.py
│   └── styles.py
│
├── rag/
│   ├── loader.py
│   ├── splitter.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── hybrid_retriever.py
│   └── keyword_retriever.py
│
├── llm/
│   ├── llm_factory.py
│   └── prompt_builder.py
│
├── services/
│   ├── chat_service.py
│   ├── rag_service.py
│   └── retriever_manager.py
│
├── database/
│   └── sqlite_manager.py
│
├── utils/
│   ├── logger.py
│   └── config.py
│
├── tests/
│
└── docs/
🔄 Current RAG Pipeline
PDF Upload
    ↓
Document Loader
    ↓
Text Splitter
    ↓
Embedding Model
    ↓
FAISS Vector Store
    ↓
Hybrid Retrieval
 ┌───────────────┴───────────────┐
 ↓                               ↓
Vector Search              Keyword Search
 ↓                               ↓
 └───────────────┬───────────────┘
                 ↓
           Merge Results
                 ↓
            Context Builder
                 ↓
              Prompt
                 ↓
           Groq LLM
                 ↓
       Streaming Response
                 ↓
            Streamlit UI
 Technologies Used
Technology	Purpose
Streamlit	Frontend UI
LangChain	LLM orchestration
Groq	LLM inference
FAISS	Vector database
HuggingFace	Embeddings
BM25	Keyword retrieval
Python	Backend
📦 Installation
1️⃣ Clone Repository
git clone https://github.com/YOUR_USERNAME/enterprise-rag-platform.git
2️⃣ Move Into Project
cd enterprise-rag-platform
3️⃣ Create Virtual Environment
Windows
python -m venv venv

Activate:

venv\Scripts\activate
4️⃣ Install Dependencies
pip install -r requirements.txt
🔑 Environment Variables

Create:

.env

Add:

GROQ_API_KEY=your_groq_api_key
▶️ Run Application
streamlit run app.py
👥 Team Collaboration Workflow
Shared Branch
develop

All team members collaborate using:

git checkout develop
Before Starting Work
git pull origin develop
After Completing Work
git add .
git commit -m "Added new feature"
git push origin develop
🏛️ Engineering Principles Applied
SOLID Principles
Single Responsibility Principle
Open/Closed Principle
System Design Concepts
Low Coupling
High Cohesion
Modular Design
Abstraction Layers
Enterprise Practices
Service Layer Architecture
Retrieval Abstraction
Shared Repository Workflow
Streaming Pipelines
📈 Current Engineering Stage

✅ Modular Architecture
✅ Streaming Responses
✅ Hybrid Retrieval
✅ Service Layer
✅ Vector Search
✅ Keyword Search
✅ Low Coupling
✅ High Cohesion

🔮 Upcoming Features
LangGraph orchestration
Query rewriting
Reranking pipeline
Persistent vector database
Multi-agent workflows
CI/CD integration
Docker deployment
Kubernetes deployment
👨‍💻 Team

D.Iswarya , G.ganga chandrika 
