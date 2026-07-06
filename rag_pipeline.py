
'''
from llama_index import VectorStoreIndex, Document
from llama_index.llms.openai import OpenAI
from supabase_fetch import fetch_documents
import os
from dotenv import load_dotenv

load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

llm = OpenAI(api_key=OPENAI_API_KEY, model="gpt-4o-mini") 

def build_index(table="water_resource"):
    data_rows = fetch_documents(table)
    docs = [Document(text=row["text"], metadata=row["metadata"]) for row in data_rows]
    index = VectorStoreIndex.from_documents(docs, llm=llm)
    return index

def query_index(index, query):
    return index.as_query_engine().query(query)


from llama_index.core import VectorStoreIndex, Document
from llama_index.llms.openai import OpenAI
from supabase_fetch import fetch_documents
import os
from dotenv import load_dotenv

load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

llm = OpenAI(api_key=OPENAI_API_KEY, model="gpt-4o-mini")

def build_index(table="water_resources"):
    data_rows = fetch_documents(table)
    docs = [Document(text=row["text"], metadata=row["metadata"]) for row in data_rows]
    index = VectorStoreIndex.from_documents(docs)
    return index

def query_index(index, query):
    return index.as_query_engine(llm=llm).query(query)


# rag_pipeline.py
from llama_index.core import VectorStoreIndex, Document
from llama_index.llms.openai import OpenAI
from llama_index.embeddings.openai import OpenAIEmbedding
from supabase_fetch import fetch_documents
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Initialize LLM and Embeddings
llm = OpenAI(api_key=OPENAI_API_KEY, model="gpt-4o-mini")
embeddings = OpenAIEmbedding(api_key=OPENAI_API_KEY)

def build_index(table="groundwater_assessments"):
    """Fetch documents from Supabase and build a vector index."""
    data_rows = fetch_documents(table)
    docs = [Document(text=row["text"], metadata=row["metadata"]) for row in data_rows]
    index = VectorStoreIndex.from_documents(docs, embedding=embeddings)
    return index

def query_index(index, query):
    """Query the index using LLM."""
    return index.as_query_engine(llm=llm).query(query)
'''

from llama_index.core import VectorStoreIndex, Document
from llama_index.llms.openai import OpenAI
from llama_index.embeddings.openai import OpenAIEmbedding
from supabase_fetch import fetch_documents
import os
from dotenv import load_dotenv

# Load OpenAI key
load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY").strip()

# Initialize LLM and embeddings
llm = OpenAI(api_key=OPENAI_API_KEY, model="gpt-4o-mini")
embeddings = OpenAIEmbedding(api_key=OPENAI_API_KEY)

def build_index(table="v_groundwater_complete"):
    """Fetch documents from Supabase and build a vector index."""
    data_rows = fetch_documents(table)
    docs = [Document(text=row["text"], metadata=row["metadata"]) for row in data_rows]
    index = VectorStoreIndex.from_documents(docs, embedding=embeddings)
    return index

def query_index(index, query):
    """Query the index using LLM."""
    return index.as_query_engine(llm=llm).query(query)
