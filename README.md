# Local RAG with Groq

A Retrieval-Augmented Generation (RAG) system that combines the power of **Groq's fast LLM inference** with **local document embeddings** to create an intelligent chatbot that can answer questions based on your documents.

## 🎯 What This Project Does

This RAG system:
1. **Ingests Documents** - Loads sample articles about AI, ML, Deep Learning, etc.
2. **Creates Embeddings** - Uses local HuggingFace models to create vector embeddings
3. **Stores in Vector DB** - Saves embeddings in ChromaDB for fast retrieval
4. **Answers Questions** - Uses Groq's LLM to generate responses based on retrieved context

## 🏗️ Architecture Flow

```
📄 Documents → 🔪 Text Splitting → 🧠 Local Embeddings → 🗄️ ChromaDB
                                                              ↓
❓ User Question → 🔍 Similarity Search → 📋 Context → 🤖 Groq LLM → 💬 Answer
```

## 📸 Sample Output

### Chat Interface
![Chat Interface](1.png)

### Question Answering with Sources
![Q&A with Sources](2.png)

## 🚀 Quick Start

### 1. Setup Environment
```bash
cp .env.example .env
# Edit .env and add your Groq API key
```

### 2. Install Dependencies
```bash
python -m venv venv
venv\Scripts\Activate
python install.py
```

### 3. Run the System
```bash
python run.py
```

### 4. Chat with Your Bot
- Opens at `http://localhost:8501`
- Ask questions like:
  - "What is artificial intelligence?"
  - "Explain machine learning concepts"
  - "How do neural networks work?"

## 🔧 Manual Setup

For step-by-step control:

```bash
# 1. Install dependencies
python install.py

# 2. Create sample data (AI/ML articles)
python create_data.py

# 3. Process and embed documents
python embed_documents.py

# 4. Start the chatbot
streamlit run chatbot.py
```

## ⚙️ Configuration

Edit `.env` file:
- `GROQ_API_KEY` - Your Groq API key (required)
- `CHAT_MODEL` - Groq model (default: llama-3.3-70b-versatile)
- `DATABASE_LOCATION` - ChromaDB storage path
- `COLLECTION_NAME` - Vector collection name

## 📁 Project Structure

```
├── install.py              # Install dependencies
├── create_data.py          # Generate sample articles
├── embed_documents.py      # Create and store embeddings
├── chatbot.py             # Streamlit chat interface
├── run.py                 # Automated pipeline runner
├── requirements.txt       # Python dependencies
├── keywords.csv          # Topics for sample data
├── .env.example          # Environment template
└── README.md             # This file
```

## 🔑 API Keys Required

**Groq API Key** (Free tier available)
- Get it from: https://console.groq.com/
- Used for: Chat completion and response generation
- Models available: llama-3.3-70b-versatile, mixtral-8x7b, etc.

## 🛠️ Technical Details

- **Embeddings**: Local HuggingFace `all-MiniLM-L6-v2` (no API needed)
- **Vector Store**: ChromaDB for similarity search
- **LLM**: Groq's fast inference API
- **Framework**: LangChain for RAG pipeline
- **Interface**: Streamlit for web UI
- **Text Splitting**: Recursive character splitter (1000 chars, 200 overlap)

## 🎯 Use Cases

- **Document Q&A**: Ask questions about your documents
- **Knowledge Base**: Create a searchable knowledge repository
- **Research Assistant**: Get quick answers with source citations
- **Learning Tool**: Understand AI/ML concepts interactively

## 🔄 How RAG Works

1. **Indexing Phase**:
   - Documents are split into chunks
   - Each chunk gets embedded into vectors
   - Vectors stored in ChromaDB with metadata

2. **Query Phase**:
   - User question is embedded
   - Similar document chunks are retrieved
   - Context + question sent to Groq LLM
   - LLM generates answer with sources

## 🚨 Troubleshooting

- **Import errors**: Run `python install.py`
- **No Groq API key**: Add key to `.env` file
- **Port 8501 busy**: Kill existing Streamlit processes
- **Embedding errors**: Check internet for model download

## 📈 Extending the Project

- Add your own documents to `create_data.py`
- Modify `keywords.csv` for different topics
- Change embedding model in `embed_documents.py`
- Customize prompt in `chatbot.py`
- Add file upload functionality