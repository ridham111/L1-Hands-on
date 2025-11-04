"""
RAG Chatbot using Groq and local embeddings
"""
import os
from dotenv import load_dotenv
import streamlit as st
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_groq import ChatGroq
from langchain_core.messages import AIMessage, HumanMessage
from langchain_core.prompts import ChatPromptTemplate
from langchain.chains import create_retrieval_chain
from langchain.chains.combine_documents import create_stuff_documents_chain

load_dotenv()

# Initialize embeddings
embeddings = HuggingFaceEmbeddings(
    model_name="all-MiniLM-L6-v2",
    model_kwargs={'device': 'cpu'}
)

# Initialize vector store
vector_store = Chroma(
    collection_name=os.getenv("COLLECTION_NAME"),
    embedding_function=embeddings,
    persist_directory=os.getenv("DATABASE_LOCATION"), 
)

# Initialize Groq
llm = ChatGroq(
    model=os.getenv("CHAT_MODEL"),
    groq_api_key=os.getenv("GROQ_API_KEY"),
    temperature=0
)

# Create retriever
retriever = vector_store.as_retriever(search_kwargs={"k": 3})

# Create prompt
system_prompt = """
You are a helpful assistant that answers questions based on the provided context.
Use the following pieces of context to answer the user's question.
If you don't know the answer based on the context, just say "I don't know".

Context: {context}

Question: {input}

Please provide a clear answer and mention the source if available.
"""

prompt = ChatPromptTemplate.from_messages([
    ("system", system_prompt),
    ("human", "{input}")
])

# Create chains
question_answer_chain = create_stuff_documents_chain(llm, prompt)
rag_chain = create_retrieval_chain(retriever, question_answer_chain)

# Streamlit app
st.set_page_config(page_title="RAG Chatbot", page_icon="🤖")
st.title("🤖 RAG Chatbot")

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display messages
for message in st.session_state.messages:
    if isinstance(message, HumanMessage):
        with st.chat_message("user"):
            st.markdown(message.content)
    elif isinstance(message, AIMessage):
        with st.chat_message("assistant"):
            st.markdown(message.content)

# Chat input
user_question = st.chat_input("Ask me anything...")

if user_question:
    with st.chat_message("user"):
        st.markdown(user_question)
    
    st.session_state.messages.append(HumanMessage(user_question))
    
    try:
        with st.spinner("Thinking..."):
            result = rag_chain.invoke({"input": user_question})
            ai_message = result["answer"]
            
            # Add sources
            if "context" in result and result["context"]:
                sources = []
                for doc in result["context"]:
                    if "source" in doc.metadata:
                        sources.append(doc.metadata["source"])
                
                if sources:
                    ai_message += f"\n\n**Sources:**\n" + "\n".join([f"- {source}" for source in set(sources)])
        
        with st.chat_message("assistant"):
            st.markdown(ai_message)
        
        st.session_state.messages.append(AIMessage(ai_message))
        
    except Exception as e:
        st.error(f"Error: {e}")
        st.info("Make sure your Groq API key is set correctly")