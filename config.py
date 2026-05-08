import os
from dotenv import load_dotenv

# Load các biến môi trường từ file .env
load_dotenv()

def check_config():
    # Lấy giá trị từ môi trường
    project_name = os.getenv("LANGCHAIN_PROJECT", "Not Set")
    openai_endpoint = os.getenv("OPENAI_API_BASE", "Not Set")
    llm_model = os.getenv("DEFAULT_LLM_MODEL", "Not Set")
    embedding_model = os.getenv("EMBEDDING_MODEL", "Not Set")

    # Kiểm tra xem các biến quan trọng có tồn tại không
    if project_name != "Not Set":
        print("✅ Config loaded successfully")
        print(f"   LangSmith project : {project_name}")
        print(f"   OpenAI endpoint   : {openai_endpoint}")
        print(f"   Default LLM model : {llm_model}")
        print(f"   Embedding model   : {embedding_model}")
    else:
        print("❌ Config failed to load. Please check your .env file.")

if __name__ == "__main__":
    check_config()