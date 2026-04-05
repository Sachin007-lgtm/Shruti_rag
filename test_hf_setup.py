#!/usr/bin/env python
"""Test script to verify HF token integration and model loading"""

from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()
hf_token = os.getenv('HF_TOKEN')

print("=" * 60)
print("🔍 HER HF Token Integration Test")
print("=" * 60)

# Test 1: Token loaded
if hf_token:
    print("✅ HF_TOKEN loaded successfully")
    print(f"   Token preview: {hf_token[:30]}...")
else:
    print("❌ HF_TOKEN not found in environment")
    exit(1)

# Test 2: Load transformers
print("\n🔄 Loading Hugging Face transformers library...")
try:
    from transformers import pipeline
    print("✅ Transformers imported successfully")
except ImportError as e:
    print(f"❌ Error importing transformers: {e}")
    exit(1)

# Test 3: Load and test small model
print("\n🔄 Loading google/flan-t5-small model...")
try:
    model = pipeline(
        task="text2text-generation",
        model="google/flan-t5-small",
        device=-1,  # Use CPU
        token=hf_token
    )
    print("✅ Model loaded successfully")
except Exception as e:
    print(f"❌ Error loading model: {e}")
    exit(1)

# Test 4: Run inference
print("\n🧪 Running test query...")
try:
    result = model(
        "What is Retrieval-Augmented Generation?",
        max_new_tokens=30
    )
    answer = result[0]["generated_text"]
    print(f"✅ Test query successful!")
    print(f"   Output: {answer}")
except Exception as e:
    print(f"❌ Error running inference: {e}")
    exit(1)

# Test 5: Test embeddings
print("\n🔄 Loading embedding model...")
try:
    from sentence_transformers import SentenceTransformer
    embedding_model = SentenceTransformer("all-MiniLM-L6-v2")
    print("✅ Embedding model loaded successfully")
    
    # Test embedding
    embeddings = embedding_model.encode(["Test sentence"], convert_to_tensor=True)
    print(f"✅ Embedding created with shape: {embeddings.shape}")
except Exception as e:
    print(f"❌ Error with embeddings: {e}")
    exit(1)

print("\n" + "=" * 60)
print("🎉 All tests passed! System is ready to use!")
print("=" * 60)
print("\nNext steps:")
print("1. Place documents in: data/documents_input/")
print("2. Run indexing: python scripts/ingest_and_index.py --config configs/config_a_university_faiss_llama.yaml --chunk-size 200")
print("3. Launch UI: python -m streamlit run scripts/demo_ui.py")
