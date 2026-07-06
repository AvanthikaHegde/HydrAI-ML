'''
from rag_pipeline import build_index, query_index

if __name__ == "__main__":
    # 1️⃣ Build the index (from Supabase table)
    index = build_index(table="water_resources")

    # 2️⃣ Test queries
    queries = [
        "What is the current groundwater level in Block A?",
        "Which regions have high salinity this year?"
        "GIVE ME THE STATISTICS of Kerala"
    ]

    # 3️⃣ Print responses
    for q in queries:
        print(f"\nQuery: {q}")
        print("Answer:", query_index(index, q))

from rag_pipeline import build_index
from multilingual_pipeline import multilingual_query

if __name__ == "__main__":
    # Build index from Supabase
    index = build_index(table="water_resources")

    # Test queries (mix of languages)
    queries = [
        "What is the salinity in Kerala?",  # English
        "केरल में लवणता क्या है?",         # Hindi
        "Kerala il salinità entha?"        # Malayalam-English mix
    ]

    for q in queries:
        print(f"\nQuery: {q}")
        print("Answer:", multilingual_query(index, q, target_lang="en"))


# main_llm.py
from rag_pipeline import build_index
from multilingual_pipeline import multilingual_query

if __name__ == "__main__":
    # Build index from Supabase
    index = build_index(table="groundwater_assessments")  # ✅ fixed table name

    # Test multilingual queries
    queries = [
        "What is the salinity in Kerala?",  # English
        "केरल में salinity क्या है?",         # Hindi
        "Kerala il salinità entha?"        # Malayalam-English mix
    ]

    for q in queries:
        print(f"\nQuery: {q}")
        print("Answer:", multilingual_query(index, q, target_lang="en"))
'''

from rag_pipeline import build_index
from multilingual_pipeline import multilingual_query

if __name__ == "__main__":
    #index = build_index(table="water_resources")
    #index=build_index("v_groundwater_complete")
    index=build_index("v_ml_analytics")

    queries = [
        "I want to drill a borewell,How much is the ground water level in Guntur?",
        "केरल में salinity क्या है?",
        "Kerala il salinità entha?",
        "Which state has the highest Rainfall",
        "கோயம்புத்தூரில் மழை அளவு எவ்வளவு"
    ]

    for q in queries:
        print(f"\nQuery: {q}")
        print("Answer:", multilingual_query(index, q, target_lang="en"))
