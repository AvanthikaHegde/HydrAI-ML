from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from rag_pipeline import build_index
from multilingual_pipeline import multilingual_query

# Initialize FastAPI
app = FastAPI(title="Groundwater Chatbot API")

# Enable CORS so that frontends can call your API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # you can replace "*" with specific frontend URLs for more security
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Build index once at startup
index = build_index(table="v_groundwater_complete")

# Request schema
class QueryRequest(BaseModel):
    query: str
    lang: str = "en"  # default input language

# Health check
@app.get("/")
def health_check():
    return {"message": "LLM API is running"}

'''
# Main endpoint
@app.post("/ask")
async def ask_question(payload: QueryRequest):
    try:
        answer = multilingual_query(index, payload.query, target_lang=payload.lang)
        return {"query": payload.query, "answer": answer}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
'''
@app.post("/ask")
async def ask_question(payload: QueryRequest):
    try:
        print(f"Received query: {payload.query}")
        print(f"Language: {payload.lang}")
        print("Starting multilingual_query...")
        
        answer = multilingual_query(index, payload.query, target_lang=payload.lang)
        
        print(f"Got answer: {answer[:100]}...")  # Print first 100 chars
        return {"query": payload.query, "answer": answer}
        
    except Exception as e:
        print(f"Error in ask_question: {str(e)}")
        import traceback
        traceback.print_exc()  # This will show the full error stack
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/test")
def test_endpoint():
    return {"message": "Server is working!", "available_endpoints": {
        "health": "GET /",
        "ask": "POST /ask",
        "docs": "GET /docs"
    }}
