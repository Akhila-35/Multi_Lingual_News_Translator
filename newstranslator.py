import streamlit as st
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM, pipeline
import torch
import time

# --- Global Setup ---
SUMMARIZER_MODEL = "facebook/bart-large-cnn"
TRANSLATOR_MODEL = "facebook/nllb-200-distilled-600M"

# Language codes
NLLB_LANG_CODES = {
    "hindi": "hin_Deva",
    "telugu": "tel_Telu",
    "kannada": "kan_Knda",
    "tamil": "tam_Taml",
    "marathi": "mar_Deva",
    "gujarati": "guj_Gujr",
    "bengali": "ben_Beng",
    "punjabi": "pan_Guru",
    "malayalam": "mal_Mlym"
}

# --- Cache Summarizer ---
@st.cache_resource
def load_summarizer():
    tokenizer = AutoTokenizer.from_pretrained(SUMMARIZER_MODEL)
    model = AutoModelForSeq2SeqLM.from_pretrained(SUMMARIZER_MODEL)
    return pipeline("summarization", model=model, tokenizer=tokenizer)

# --- Cache Translator ---
@st.cache_resource
def load_translator():
    device = "cuda" if torch.cuda.is_available() else "cpu"
    tokenizer = AutoTokenizer.from_pretrained(TRANSLATOR_MODEL)
    model = AutoModelForSeq2SeqLM.from_pretrained(
        TRANSLATOR_MODEL,
        torch_dtype=torch.float16 if device == "cuda" else None
    ).to(device)
    return tokenizer, model, device

# --- Translation Function ---
def translate_text(text: str, target_lang: str):
    tokenizer, model, device = load_translator()
    target_lang_code = NLLB_LANG_CODES.get(target_lang.lower())
    if not target_lang_code:
        return f"Unsupported language: {target_lang}"

    translator = pipeline(
        "translation",
        model=model,
        tokenizer=tokenizer,
        src_lang="eng_Latn",
        tgt_lang=target_lang_code,
        device=0 if device == "cuda" else -1
    )
    result = translator(text, max_length=512)
    return result[0]['translation_text']

# --- Streamlit App ---
def main():
    st.title("📰 Multilingual News Summarizer")
    st.markdown("Summarize English news articles and translate summaries into Indian languages using BART + NLLB models.")

    # Input
    article = st.text_area(
        "Paste or write a news article in English:",
        height=250,
        value="India's space agency ISRO has successfully launched a new Earth observation satellite. The satellite is designed to monitor environmental changes and assist in disaster management."
    )

    # Language selection
    lang_choices = sorted([lang.capitalize() for lang in NLLB_LANG_CODES.keys()])
    target_lang = st.selectbox("Select translation language:", lang_choices, index=lang_choices.index("Hindi"))

    if st.button("Summarize & Translate"):
        if not article.strip():
            st.warning("Please enter an article to summarize.")
            return

        with st.spinner("Summarizing..."):
            summarizer = load_summarizer()
            summary = summarizer(article, max_length=130, min_length=30, do_sample=False)[0]['summary_text']

        st.subheader("📝 English Summary")
        st.text_area("Summary (English):", summary, height=150)

        with st.spinner(f"Translating to {target_lang}..."):
            translated_summary = translate_text(summary, target_lang)

        st.subheader(f"🌐 Translated Summary ({target_lang})")
        st.text_area("Summary (Translated):", translated_summary, height=150)

if __name__ == "__main__":
    main()