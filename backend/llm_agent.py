from llama_index.core import VectorStoreIndex, SimpleDirectoryReader
from llama_index.llms.openai import OpenAI
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from dotenv import load_dotenv
import os

load_dotenv()

def get_query_engine():
    # Load documents
    documents = SimpleDirectoryReader("kb", recursive=True, required_exts=[".md"]).load_data()

    # Load embedding model
    embed_model = HuggingFaceEmbedding(model_name="all-MiniLM-L6-v2")

    # Load LLM via OpenRouter
    llm = OpenAI(
        model=os.environ["MODEL_NAME"],
        api_key=os.environ["OPENAI_API_KEY"],
        api_base=os.environ["OPENAI_API_BASE"],
    )

    # Create vector index
    index = VectorStoreIndex.from_documents(documents, embed_model=embed_model)

    # Return query engine
    return index.as_query_engine(llm=llm)
