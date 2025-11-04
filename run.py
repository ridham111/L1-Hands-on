"""
Run the complete RAG pipeline
"""
import subprocess
import sys

def run_command(command, description):
    print(f"\n{'='*50}")
    print(f"STEP: {description}")
    print(f"{'='*50}")
    
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(result.stdout)
        if result.stderr:
            print("Warnings:", result.stderr)
        return True
    except subprocess.CalledProcessError as e:
        print(f"Error: {e}")
        print(f"Output: {e.stdout}")
        print(f"Error: {e.stderr}")
        return False

def main():
    print("Starting RAG Pipeline")
    
    # Create sample data
    print("\nCreating sample data...")
    if not run_command("python create_data.py", "Creating sample articles"):
        print("Failed to create data")
        return
    
    # Embed documents
    print("\nEmbedding documents...")
    if not run_command("python embed_documents.py", "Creating embeddings"):
        print("Failed to embed documents")
        return
    
    # Start chatbot
    print("\nStarting chatbot...")
    print("Opening at http://localhost:8501")
    print("Press Ctrl+C to stop")
    
    run_command("streamlit run chatbot.py", "Starting chatbot")

if __name__ == "__main__":
    main()