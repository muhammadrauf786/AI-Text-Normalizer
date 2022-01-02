# Product Requirements Document (PRD)

**Project Title:** Day 064 - AI Text Normalizer
**Category:** Python & Pandas - AI Data Engineering
**Target Audience:** NLP Engineers, Data Analysts.

## 1. Executive Summary & Objective
The "AI Text Normalizer" takes a pandas column containing highly unformatted, messy text (e.g., social media comments with emojis, slang, and typos) and normalizes it into formal, grammatically correct English suitable for downstream NLP tasks like Sentiment Analysis or Topic Modeling.

## 2. Core Features & Capabilities
- **Slang Translation:** Converts things like "idk tbh" to "I do not know, to be honest".
- **Spell Check & Grammar:** Fixes typos and punctuation automatically.
- **Batch Processing:** Uses `df.apply()` with chunking to process text quickly.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Paradigm:** Pandas `.apply()` wrappers.
- **Argument Parsing:** `argparse`.
- **Dependencies:** `python-dotenv`, `openai`, `pandas`, `tqdm`.

### 3.1 Required Directory Structure
```text
Day_064_AI_Text_Normalizer/
├── Day_064_AI_Text_Normalizer_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   ├── __init__.py
│   ├── normalizer.py
│   └── pandas_wrapper.py
└── tests/
    ├── __init__.py
    └── test_normalizer.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** "NLP/Text Processing" style.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Init text normalizer project`.
  - **Commit 2:** Message: `Add pandas wrapper and progress bar`.
  - **Commit 3:** Message: `Integrate LLM slang and grammar correction`.

## 5. Security & Edge Cases
- **Meaning Alteration:** The LLM might accidentally change the meaning of the sentence while fixing grammar. Prompt engineering must strictly enforce preservation of the original intent.
