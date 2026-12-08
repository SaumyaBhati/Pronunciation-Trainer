# English Pronunciation and Phonetics Trainer

A Streamlit application with two main sections: **Practice** and **Learn**.

## Features
- Made to target speakers of Indic languages.
- Custom words, phrases and short sentences for practice.
- Google Translate TTS reference audio with separate UK (`co.uk`) and US (`com`) endpoints.
- Optional CUBE dictionary lookup for individual words (British English entries only).
- Browser microphone recording and experimental Wav2Vec2 + DTW acoustic-similarity comparison.
- Suggested sound-focused words, short guided notes and minimal-pair drills.
- Existing project IPA strings are preserved as supplied.

## Run on Windows

```cmd
py -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

The first scoring attempt downloads `facebook/wav2vec2-base` if it is not already cached. The model is pretrained; this project does not claim to have trained it.

## Notes and limitations
- Google Translate TTS requires an internet connection. UK audio uses `tld="co.uk"`; US audio uses `tld="com"`. The exact voice can vary by Google's service behaviour.
- CUBE is a British English dictionary. Its lookup is best-effort and may fail if the website is unavailable or changes its HTML.
- The Wav2Vec2 + DTW score is an experimental acoustic similarity estimate, not a validated pronunciation grade. It does not identify a specific phoneme error.
- Do not interpret the score as proof that two phonemes are distinguished.
