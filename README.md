# CodeAlpha_FAQ_Chatbot

FAQ Chatbot for the CodeAlpha Artificial Intelligence internship.

## Features

- Loads FAQ questions and answers from JSON
- Tokenizes and cleans user questions
- Uses synonym normalization for common FAQ wording
- Matches the best answer with cosine similarity
- Streamlit chat-style interface
- Unit tests for matching and fallback behavior

## Run Tests

```powershell
python -m unittest discover -s tests -v
```

## Run Demo

```powershell
python run_demo.py
```

Demo output is written to `outputs/faq_demo.txt`.

## Run UI

```powershell
python -m pip install -r requirements.txt
streamlit run apps/faq_chatbot_app.py
```

## Files

- `codealpha_ai/faq_chatbot.py` - NLP preprocessing and FAQ matching
- `data/faqs.json` - sample FAQ dataset
- `apps/faq_chatbot_app.py` - Streamlit interface
- `tests/test_faq_chatbot.py` - automated tests
