"""
Day 064 - AI Text Normalizer
src/normalizer.py

Handles OpenAI queries to translate slang, correct grammar, and normalize text sentences.
"""

import os
import sys
import openai
from dotenv import load_dotenv

load_dotenv()

def normalize_text(text: str) -> str:
    """
    Normalizes a single text string by translating slang, fixing typos, and checking grammar.
    Ensures that the original intent/meaning is preserved.
    """
    if not text or not isinstance(text, str) or not text.strip():
        return text
        
    key = os.getenv("OPENAI_API_KEY")
    if not key:
        # Fallback text cleaner for testing
        return text.strip()
        
    client = openai.OpenAI(api_key=key)
    
    system_prompt = (
        "You are an NLP Preprocessing Assistant.\n"
        "Normalize the user's messy text (slang, typos, shortcuts, emoji-heavy sentences) into formal, grammatically correct English.\n"
        "Rules:\n"
        "1. Correct all typos, punctuation, spelling, and translate slang (e.g. 'idk tbh' -> 'I do not know, to be honest').\n"
        "2. Do NOT change the meaning or intent of the text. Keep key nouns and names identical.\n"
        "3. Output ONLY the normalized clean string, with no quotes or wrapper text."
    )
    
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": text}
            ],
            temperature=0.1
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        print(f"⚠️ Text normalization failed: {e}")
        return text
