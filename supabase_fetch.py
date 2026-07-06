'''
from supabase import create_client
import os
from dotenv import load_dotenv

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

def fetch_documents(table="water_resources"):
    res = supabase.table(table).select("*").execute()
    docs = []
    for row in res.data:
         # Convert row dict → flat string for LLM
        text = "\n".join([f"{k}: {v}" for k, v in row.items()])
        docs.append({"text": text, "metadata": {"id": row.get("id")}})
    return docs

# supabase_fetch.py
from supabase import create_client
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

def fetch_documents(table="groundwater_assessments"):
    """Fetch all rows from Supabase table and return in LLM-friendly format."""
    res = supabase.table(table).select("*").execute()
    docs = []
    for row in res.data:
        # Convert each row dict → flat string for LLM
        text = "\n".join([f"{k}: {v}" for k, v in row.items()])
        docs.append({"text": text, "metadata": {"id": row.get("id")}})
    return docs

def fetch_documents(table="groundwater_assessments"):
    res = supabase.table(table).select("*").execute()
    docs = []
    for row in res.data:
        text = "\n".join([f"{k}: {v}" for k, v in row.items()])
        docs.append({"text": text, "metadata": {"id": row.get("id")}})
    return docs
'''

from supabase import create_client
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL").strip()
SUPABASE_KEY = os.getenv("SUPABASE_KEY").strip()

print("Connecting to Supabase:", SUPABASE_URL)  # optional debug

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

def fetch_documents(table="v_groundwater_complete"):
    res = supabase.table(table).select("*").execute()
    docs = []
    for row in res.data:
        text = "\n".join([f"{k}: {v}" for k, v in row.items()])
        docs.append({"text": text, "metadata": {"id": row.get("id")}})
    return docs

