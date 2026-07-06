
from rag_pipeline import build_index, query_index
from openai import OpenAI
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Initialize OpenAI client
client = OpenAI(api_key=OPENAI_API_KEY)

def detect_and_translate(query: str, target_lang="en") -> str:
    """
    Detects language and translates query to target_lang (default: English).
    """
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": f"You are a translation engine. Translate the following text to {target_lang} only."},
            {"role": "user", "content": query}
        ]
    )
    return response.choices[0].message.content.strip()
'''
def multilingual_query(index, query: str, target_lang="en"):
    """
    Handles multilingual queries:
    1. Translate to English for RAG.
    2. Query the index.
    3. You must translate answer back to query language.
    """
    # Translate user query → English
    translated_query = detect_and_translate(query, target_lang="en")

    # Query index
    response = query_index(index, translated_query)

    # If original query wasn't English → translate back
    if target_lang != "en":
        response = detect_and_translate(response, target_lang=target_lang)

    return response


# multilingual_pipeline.py
from rag_pipeline import query_index
from openai import OpenAI
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Initialize OpenAI client
client = OpenAI(api_key=OPENAI_API_KEY)

def detect_and_translate(text: str, target_lang="en") -> str:
    """
    Translate text to target language (default English).
    """
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": f"You are a translation engine. Translate the following text to {target_lang} only."},
            {"role": "user", "content": text}
        ]
    )
    return response.choices[0].message.content.strip()

def multilingual_query(index, query: str, target_lang="en"):
    """
    Handles multilingual queries:
    1. Translate query → English for RAG.
    2. Query the vector index.
    3. Translate answer back to original language if needed.
    """
    # Translate user query → English
    translated_query = detect_and_translate(query, target_lang="en")

    # Query vector index
    response = query_index(index, translated_query)

    # Translate back only if original query wasn't English
    if target_lang != "en":
        response = detect_and_translate(response, target_lang=target_lang)

    return response

    The one below is the one


def multilingual_query(index, query: str, target_lang="en"):
    """
    Handles multilingual queries:
    1. Translate to English for RAG.
    2. Query the index.
    3. You must translate answer back to query language.
    """
    # Translate user query → English
    translated_query = detect_and_translate(query, target_lang="en")
    
    # Query index
    response_obj = query_index(index, translated_query)
    
    # Extract text from Response object
    if hasattr(response_obj, 'response'):
        response_text = response_obj.response
    else:
        response_text = str(response_obj)
    
    # If original query wasn't English → translate back
    if target_lang != "en":
        response_text = detect_and_translate(response_text, target_lang=target_lang)
    
    return response_text
'''

from rag_pipeline import build_index, query_index
from openai import OpenAI
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Initialize OpenAI client
client = OpenAI(api_key=OPENAI_API_KEY)

def enhanced_translate_with_context(text: str, target_lang="en", context="groundwater") -> str:
    """
    Enhanced translation that preserves technical and regional terms.
    """
    system_prompt = f"""You are a specialized translator for {context} domain queries. 
    
    When translating to {target_lang}:
    1. Preserve technical terms related to groundwater, geology, and water resources
    2. Keep location names, district names, and place names unchanged
    3. Maintain scientific units and measurements
    4. Focus on the core meaning while preserving domain-specific terminology
    
    If translating groundwater-related queries, keep terms like:
    - Borewell, groundwater, water table, aquifer
    - District names, state names, geographical locations
    - Technical measurements and units
    
    Translate only the general language structure, not the technical content."""
    
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": text}
        ]
    )
    return response.choices[0].message.content.strip()

def detect_language(query: str) -> str:
    """
    Detect the language of the input query.
    """
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Detect the language of the following text. Respond with only the language name in English (e.g., 'Hindi', 'English', 'Tamil', 'Malayalam')."},
            {"role": "user", "content": query}
        ]
    )
    return response.choices[0].message.content.strip().lower()

def multilingual_query(index, query: str, target_lang="en"):
    """
    Enhanced multilingual query that preserves database context.
    """
    # Detect original language
    original_lang = detect_language(query)
    
    # Step 1: Enhance the query for better retrieval (regardless of language)
    enhanced_query = enhance_query_for_retrieval(query, original_lang)
    
    # Step 2: Query the database with enhanced query
    response_obj = query_index(index, enhanced_query)
    
    # Extract text from Response object
    if hasattr(response_obj, 'response'):
        response_text = response_obj.response
    else:
        response_text = str(response_obj)
    
    # Step 3: Format response in target language while preserving data
    if target_lang != "en" and original_lang != "english":
        response_text = format_response_for_language(response_text, target_lang, original_lang)
    
    return response_text

def enhance_query_for_retrieval(query: str, original_lang: str) -> str:
    """
    Enhance query for better database retrieval without losing meaning.
    """
    system_prompt = f"""You are a groundwater database query optimizer. 
    
    The user query is in {original_lang}. Your task is to:
    1. If the query is not in English, translate it to English BUT preserve all location names, technical terms, and specific references
    2. Expand the query to include relevant groundwater terms that would help find database matches
    3. Keep the core intent while making it more searchable
    
    For example:
    - "पानी कहाँ मिलेगा" → "Where can I find groundwater? water availability location"
    - "Borewell depth" → "Borewell depth groundwater drilling water table"
    
    Respond with only the enhanced query."""
    
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": query}
        ]
    )
    return response.choices[0].message.content.strip()

def format_response_for_language(response: str, target_lang: str, original_lang: str) -> str:
    """
    Format the database response in the target language while preserving data integrity.
    """
    system_prompt = f"""You are formatting a groundwater database response for a user who asked in {original_lang} and wants the answer in {target_lang}.

    CRITICAL INSTRUCTIONS:
    1. Translate the explanatory text to {target_lang}
    2. NEVER translate: numbers, measurements, location names, district names, technical values
    3. Keep all data points exactly as they are (rainfall: 1053.5mm, extraction: 69.4%, etc.)
    4. Preserve the structure and all factual information
    5. Only translate the connecting words and explanations
    
    Example:
    English: "Groundwater in Bijnor district has 1053.5mm rainfall"
    Hindi: "बिजनौर जिले में भूजल में 1053.5mm वर्षा होती है"
    
    Maintain data accuracy while making it linguistically appropriate."""
    
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": response}
        ]
    )
    return response.choices[0].message.content.strip()
