import io
import re

import requests
import streamlit as st
from bs4 import BeautifulSoup
from gtts import gTTS
from pathlib import Path

from content import INDIC_PHONETICS
from extras import (ASPIRATION, ED_RULES, HINTS, PAIRS, STRESS, WEAK, CLUSTER_GROUPS, RETROFLEX_NOTES, VOWEL_GLIDES)
from scoring import HIGH, LOW, score_attempt
from phoneme_scoring import recognize_phonemes, compare_phonemes
from phoneme_chart import render_chart

st.set_page_config(page_title="English Pronunciation Trainer", page_icon="📖", layout="wide")

# Google Translate endpoints: "co.uk" gives a British voice, "us" an American one.
# (".com" is localised by Google, which can return an Indian voice from India.)
TLD = {"British English": "co.uk", "American English": "us"}
DEFAULT_TEXT = "The weather is very wet today."


@st.cache_data(show_spinner=False, ttl=60 * 60 * 24)
def make_reference_audio(text: str, accent: str) -> bytes:
    buf = io.BytesIO()
    gTTS(text=text, lang="en", tld=TLD[accent], slow=False).write_to_fp(buf)
    return buf.getvalue()


@st.cache_data(show_spinner=False, ttl=60 * 60 * 12)
def cube_lookup(word: str):
    url = "".join(["http://", "seas3.", "elte.hu/", "cube/", "index.pl"])
    target = word.strip()
    params = {
        "s": target,
        "fullw": "on",
        "t": "",
        "syllcount": "",
        "maxout": "",
        "wfreq": "0-9",
    }
    response = requests.get(url, params=params, timeout=12, headers={"User-Agent": "Mozilla/5.0"})
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")
    found = []

    for tr in soup.find_all("tr"):
        # 1. Ignore outer layout rows that wrap nested tables (prevents UI dump)
        if tr.find("table"):
            continue

        cells = [td.get_text(" ", strip=True) for td in tr.find_all("td", recursive=False)]
        if len(cells) >= 3:
            clean_word = re.sub(r"[▷▶►]+", "", cells[1]).strip()
            ipa = " ".join(cells[2].split())

            # 2. Keep ONLY exact single-word matches (blocks "thank you", "a la carte", etc.)
            if clean_word.casefold() == target.casefold() and ipa:
                found.append((clean_word, ipa))

    return list(dict.fromkeys(found))


def go_practice(text):
    """Button callback: send a word to the Practice page."""
    st.session_state["pending_text"] = text
    st.session_state["page"] = "Practice"


def play(text, key):
    """A small listen button that shows an audio player for the chosen accent."""
    if st.button(f"▶ {text}", key=key):
        try:
            st.audio(make_reference_audio(text, st.session_state["accent"]), format="audio/mp3")
        except Exception as exc:
            st.error(f"Could not fetch audio: {exc}")


SUGGESTIONS = []
for category_key, category in INDIC_PHONETICS.items():
    for word, details in category["words"].items():
        SUGGESTIONS.append({"word": word, "category": category["title"], "category_key": category_key, **details})

def find_expected_ipa(text):
    target = text.strip().casefold()

    for category in INDIC_PHONETICS.values():
        for word, details in category["words"].items():
            if word.casefold() == target:
                return details["ipa"]

    return None

st.session_state.setdefault("history", [])
st.session_state.setdefault("page", "Practice")
st.session_state.setdefault("accent", "British English")

# ------------------------------------------------------------------ sidebar
with st.sidebar:
    st.markdown("### Contents")
    st.radio("Go to", ["Practice", "Learn", "Phoneme Chart"], key="page", label_visibility="collapsed")
    st.markdown("### Reference voice")
    st.radio("Accent", list(TLD), key="accent", label_visibility="collapsed")
    st.caption("British: Google UK voice. American: Google US voice. Transcriptions are British (CUBE / SSB).")
    with st.expander("Score calibration"):
        low = st.slider("Distance that gives 100", 0.0, 1.0, float(LOW), 0.01)
        high = st.slider("Distance that gives 0", 0.1, 2.0, float(HIGH), 0.01)
        if high <= low:
            st.warning("The distance for 0 must be greater than the distance for 100.")
    st.caption("Tip: record a word correctly and note the distance, then record a wrong one and set the sliders between the two.")

st.markdown("<div class='eyebrow'>ENGLISH PRONUNCIATION · A PRACTICAL GUIDE</div>", unsafe_allow_html=True)
st.title("English Pronunciation Trainer")
st.caption("Listen, practise, and explore the sounds of English at your own pace.")
accent = st.session_state["accent"]

# ================================================================== PRACTICE
if st.session_state["page"] == "Practice":
    if "pending_text" in st.session_state:
        st.session_state["practice_text"] = st.session_state.pop("pending_text")
    elif "practice_text" not in st.session_state:
        st.session_state["practice_text"] = DEFAULT_TEXT

    st.header("Practice a word or sentence")
    st.write("Enter something you would like to say. Listen to a reference, then record yourself and compare the two.")
    practice_text = st.text_area("Your text", key="practice_text", height=105, max_chars=240,
                                 placeholder="Type a word, phrase, or short sentence…")
    text = practice_text.strip()

    if st.button("Play reference audio", type="primary", disabled=not text):
        try:
            with st.spinner("Getting the reference audio…"):
                st.session_state["last_reference"] = make_reference_audio(text, accent)
            st.session_state["last_reference_text"] = text
            st.session_state["last_reference_accent"] = accent
        except Exception as exc:
            st.error(f"Google Translate audio could not be fetched: {exc}")
    have_ref = (st.session_state.get("last_reference") is not None
                and st.session_state.get("last_reference_text") == text
                and st.session_state.get("last_reference_accent") == accent)
    if have_ref:
        st.audio(st.session_state["last_reference"], format="audio/mp3")

    st.subheader("CUBE transcription")
    st.caption("Looks up each word in CUBE (Current British English), where entries exist. These are British transcriptions, whichever reference voice you choose.")
    if st.button("Fetch CUBE transcriptions", disabled=not text):
        tokens = re.findall(r"[A-Za-z]+(?:['’][A-Za-z]+)?", text)
        results = {}
        try:
            with st.spinner("Looking up words in CUBE…"):
                for w in list(dict.fromkeys(tokens))[:10]:
                    results[w] = cube_lookup(w)
            st.session_state["cube_results"] = results
        except Exception as exc:
            st.warning(f"CUBE could not be reached right now: {exc}")
    for w, entries in (st.session_state.get("cube_results") or {}).items():
        if entries:
            for entry_word, ipa in entries:
                st.markdown(f"**{entry_word}**　<span class='ipa'>{ipa}</span>", unsafe_allow_html=True)
        else:
            st.write(f"{w} — no matching CUBE entry found.")

    st.subheader("Record your pronunciation")
    st.write("Record the same text you used for the reference. The score is an experimental acoustic-similarity estimate.")
    recording = st.audio_input("Record yourself")
    if recording is not None:
        st.audio(recording)
        if not have_ref:
            st.info("Fetch the reference audio above (for this text and accent) before evaluating.")
        elif high <= low:
            st.error("Fix the score calibration in the sidebar first.")
        elif st.button("Compare my recording", type="primary"):
            with st.spinner("Loading the acoustic model and comparing the recordings… (the first run can take a while)"):
                try:
                    expected_ipa = find_expected_ipa(text)

                    if expected_ipa:
                        detected = recognize_phonemes(
                            io.BytesIO(recording.getvalue())
                        )

                        result = {
                            "ok": True,
                            "expected_ipa": expected_ipa,
                            "detected_phonemes": detected,
                            "comparison": compare_phonemes(
                                expected_ipa,
                                detected
                            )
                        }
                    else:
                        result = score_attempt(
                            io.BytesIO(recording.getvalue()),
                            io.BytesIO(st.session_state["last_reference"]),
                            float(low),
                            float(high)
                        )
                except Exception as exc:
                    result = {"ok": False, "message": str(exc)}
            if not result.get("ok"):
                st.error(result.get("message", "The comparison could not be completed."))
            else:
                if "score" in result:
                    score = result["score"]
                    st.metric("Acoustic similarity estimate", f"{score}/100")
                if result.get("comparison"):
                    st.subheader("Phoneme assessment")

                    st.write("Expected:", result["expected_ipa"])
                    st.write(
                        "Detected:",
                        " ".join(result["detected_phonemes"])
                    )

                    for item in result["comparison"]:
                        expected = item["expected"]
                        detected = item["detected"]
                        status = item["status"]

                        if status == "correct":
                            st.success(f"{expected} — Correct")
                        elif status == "substitution":
                            st.error(f"{expected} → {detected} — Sound substitution")
                        elif status == "omission":
                            st.warning(f"{expected} — Sound possibly omitted")
                        elif status == "insertion":
                            st.warning(f"{detected} — Additional sound detected")
                if "distance" in result:
                    st.caption(
                        f"DTW distance: {result['distance']:.4f} · "
                        f"Recording: {result['duration']:.1f} s · "
                        f"Peak level: {result['peak']:.3f}"
                    )
                if "score" in result:
                    if score >= 75:
                        st.success("This recording is acoustically close to the reference. Keep practising.")
                    elif score >= 50:
                        st.info("There is some similarity. Listen again and try another recording.")
                    else:
                        st.warning("The recording differs from the reference. Listen once more and repeat the text.")
                if result.get("comparison"):
                    st.caption(
                        "Phoneme recognition is experimental. "
                        "Detected substitutions and omissions are estimates, "
                        "not a validated pronunciation grade."
                    )
                elif "score" in result:
                    st.caption(
                        "This score compares Wav2Vec2 acoustic representations "
                        "using Dynamic Time Warping. It is experimental."
                    )
                if "score" in result:
                    st.session_state.history.append({"text": text, "score": score})

    st.divider()
    st.subheader("Choose a sound to focus on")
    st.write("Select a word to load it into the practice box.")
    chosen = st.selectbox("Sound group", ["All sounds"] + list(INDIC_PHONETICS),
                          format_func=lambda k: "All sounds" if k == "All sounds" else INDIC_PHONETICS[k]["title"])
    visible = SUGGESTIONS if chosen == "All sounds" else [x for x in SUGGESTIONS if x["category_key"] == chosen]
    cols = st.columns(3)
    for i, item in enumerate(visible):
        with cols[i % 3], st.container(border=True):
            st.caption(item["category"])
            st.markdown(f"**{item['word'].capitalize()}**　<span class='ipa'>{item['ipa']}</span>", unsafe_allow_html=True)
            st.button("Practise this", key=f"pick_{item['word']}", on_click=go_practice, args=(item["word"],))
    if st.session_state.history:
        with st.expander("Recent practice attempts"):
            for item in reversed(st.session_state.history[-8:]):
                st.write(f"{item['text']} — {item['score']}/100")

# ================================================================== LEARN
elif st.session_state["page"] == "Learn":
    st.header("Learn the sounds")
    st.write("Eight short lessons on pronunciation features that often need extra practice for Indic learners.")
    if accent == "American English":
        st.caption("The reference voice is American; IPA examples and the existing word transcriptions remain British (CUBE / SSB).")

    lesson_names = [
        "1. Word stress, schwa and connected speech",
        "2. Vowels: pure vowels and closing diphthongs",
        "3. /v/ and /w/: fricative vs approximant",
        "4. /θ/ and /ð/: dental fricatives",
        "5. Alveolar /t, d/ vs retroflex /ʈ, ɖ/",
        "6. Consonant clusters without extra vowels",
        "7. Aspiration of /p, t, k/",
        "8. /ʤ/, /z/ and /ʒ/",
    ]
    topic = st.selectbox("Choose a lesson", lesson_names, key="learn_topic")

    def example_row(words, prefix):
        cols = st.columns(min(len(words), 4))
        for i, word in enumerate(words):
            with cols[i % len(cols)]:
                play(word, f"{prefix}_{i}_{word}")
                st.caption(word)

    if topic.startswith("1."):
        st.markdown("### Give the important syllable prominence")
        st.write("English words do not give every syllable equal weight. A stressed syllable is usually clearer and more prominent; unstressed vowels may reduce to schwa /ə/ or /ɪ/.")
        for w, ipa, *_ in STRESS:
            with st.container(border=True):
                st.markdown(f"**{w}**　<span class='ipa'>{ipa}</span>", unsafe_allow_html=True)
                play(w, f"stress_{w}")
        st.markdown("### Weak forms in phrases")
        st.write("Short grammatical words often have a strong form when emphasised and a reduced weak form in ordinary connected speech.")
        head = st.columns([.8, 1.2, 1.2, 2.2])
        for col, label in zip(head, ["Word", "Strong form", "Weak form", "Phrase"]): col.markdown(f"**{label}**")
        for i, (w, strong, weak, phrase) in enumerate(WEAK):
            row = st.columns([.8, 1.2, 1.2, 2.2])
            row[0].write(w)
            row[1].markdown(f"<span class='ipa'>{strong}</span>", unsafe_allow_html=True)
            row[2].markdown(f"<span class='ipa'>{weak}</span>", unsafe_allow_html=True)
            with row[3]: play(phrase, f"weak_{i}_{w}")
        st.markdown("### Past-tense -ed")
        st.write("The spelling is the same, but the ending depends on the final sound of the verb stem—not simply the final letter.")
        for ending, when, examples in ED_RULES:
            with st.container(border=True):
                st.markdown(f"**<span class='ipa'>{ending}</span>** — {when}", unsafe_allow_html=True)
                example_row(examples, f"ed_{ending.replace('/', '').replace(' ', '')}")

    elif topic.startswith("2."):
        st.markdown("### A pure vowel stays relatively steady; a diphthong moves")
        st.write("A monophthong is produced with a comparatively stable tongue and jaw position. A closing diphthong moves towards a closer vowel position during the same syllable. Do not turn the glide into a separate syllable.")
        for name, symbol, description, words, cue in VOWEL_GLIDES:
            with st.container(border=True):
                st.markdown(f"**{name}**　<span class='ipa'>{symbol}</span>", unsafe_allow_html=True)
                st.write(description)
                st.caption(cue)
                example_row(words, f"glide_{name.lower().replace(' ', '_')}")
        st.markdown("### Compare with the existing vowel set")
        st.write("The DRESS /ɛ/, TRAP /a/ and PALM /ɑ/ examples already in this project are useful for comparing vowel quality. The FACE and GOAT lessons add movement, not just a different vowel target.")
        for key in ["e_a_ɑ_vowel_quality"]:
            lesson = INDIC_PHONETICS[key]
            for word, d in lesson["words"].items():
                st.markdown(f"**{word}**　<span class='ipa'>{d['ipa']}</span> — {d['target_description']}", unsafe_allow_html=True)
                play(word, f"vowel_quality_{word}")

    elif topic.startswith("3.") or topic.startswith("4.") or topic.startswith("8."):
        key = "v_w_merger" if topic.startswith("3.") else "dental_fricatives" if topic.startswith("4.") else "dʒ_z_ʒ_contrast"
        lesson = INDIC_PHONETICS[key]
        st.markdown(f"<div class='note'>{lesson['problem']}</div>", unsafe_allow_html=True)
        word = st.selectbox("Example word", list(lesson["words"]), key=f"learn_word_{key}")
        d = lesson["words"][word]
        st.markdown(f"## {word.capitalize()}　<span class='ipa'>{d['ipa']}</span>", unsafe_allow_html=True)
        st.markdown(f"**Target sound:** <span class='ipa'>{d['target']}</span>　·　{d['target_description']}", unsafe_allow_html=True)
        a, b, c = st.columns(3)
        a.markdown(f"**Place**\n\n{d['place']}")
        b.markdown(f"**Manner**\n\n{d['manner']}")
        c.markdown(f"**Voicing**\n\n{d['voicing']}")
        play(word, f"learn_play_{key}_{word}")
        st.markdown("### How to make the sound")
        st.write(d["tip"])
        st.caption(d["airflow"])
        st.markdown(f"**Remember:** {d['contrast']}")
        st.markdown(f"**In a sentence:** “{d['sentence']}”")
        st.button("Practise this word", type="primary", key=f"learn_to_practice_{key}", on_click=go_practice, args=(word,))
        if key == "v_w_merger":
            st.info("Indic-language note: the letter व may be realised differently across languages and speakers. Use the lip–teeth contact and airflow cues above rather than assuming it is identical to English /v/ or /w/.")
        elif key == "dental_fricatives":
            st.info("Indic-language cue: /t̪/ and /d̪/ can help you find the dental area, but /θ/ and /ð/ require continuous friction rather than a complete stop and release.")

    elif topic.startswith("5."):
        st.markdown("### Where the tongue makes contact")
        st.write("For English /t, d/, the tongue tip or blade contacts the alveolar ridge just behind the upper teeth. Retroflex /ʈ, ɖ/ are made farther back, with the tongue tip curled or retracted. Do not substitute one place of articulation for the other when producing English words.")
        st.markdown("**English alveolar stops:** <span class='ipa'>/t, d/</span>　　**Retroflex stops:** <span class='ipa'>/ʈ, ɖ/</span>", unsafe_allow_html=True)
        for sound, cue, words in RETROFLEX_NOTES:
            with st.container(border=True):
                st.markdown(f"**{sound}**")
                st.write(cue)
                st.caption("Examples / comparison: " + " · ".join(words))
        st.warning("This is an articulation comparison, not a claim that English /t/ and /d/ form minimal pairs with /ʈ/ and /ɖ/ in English.")

    elif topic.startswith("6."):
        st.markdown("### Move directly between consonants")
        st.write("In a consonant cluster, adjacent consonants belong together without an extra vowel being inserted between them. Practise the sequence slowly, then increase the speed while keeping the consonants distinct.")
        for label, words, cue in CLUSTER_GROUPS:
            with st.container(border=True):
                st.markdown(f"**{label}**")
                st.write(cue)
                example_row(words, f"cluster_{label.replace('-', '_')}")
        st.info("Try saying *school* rather than adding a vowel before /sk/, and *film* without inserting a vowel between the final consonants.")

    elif topic.startswith("7."):
        st.markdown("### The puff of air after a voiceless plosive")
        st.write("In English, /p, t, k/ are typically aspirated at the beginning of a stressed syllable, as in *pin, top, kill*. They are generally unaspirated after /s/ in the same onset, as in *spin, stop, skill*.")
        st.write("Hold your hand in front of your mouth: compare the puff in the first word of each pair with the much weaker puff after /s/.")
        for a_word, a_ipa, b_word, b_ipa in ASPIRATION:
            with st.container(border=True):
                c1, c2 = st.columns(2)
                with c1:
                    st.markdown(f"**{a_word}**　<span class='ipa'>{a_ipa}</span> — aspirated", unsafe_allow_html=True)
                    play(a_word, f"asp_{a_word}")
                with c2:
                    st.markdown(f"**{b_word}**　<span class='ipa'>{b_ipa}</span> — unaspirated after /s/", unsafe_allow_html=True)
                    play(b_word, f"asp_{b_word}")

    st.divider()
    st.subheader("Minimal-pair practice")
    st.write("Listen to both words and notice the sound that changes. These are useful contrasts to revisit after the lesson.")
    for label, first, second, hint in PAIRS:
        with st.container(border=True):
            st.markdown(f"**{label}**")
            st.write(hint)
            p1, p2, p3 = st.columns([1, 1, 1])
            with p1: play(first, f"pair_play_{first}")
            with p2: play(second, f"pair_play_{second}")
            p3.button("Practise both", key=f"pair_{first}_{second}", on_click=go_practice, args=(f"{first} {second}",))

    with st.expander("Indic-language articulation reminders"):
        st.write("Use familiar articulations as starting points, not as exact equivalents. Languages and individual accents differ; the goal is to notice tongue position, lip shape, voicing and airflow.")
        for sound, tip, words in HINTS:
            st.markdown(f"**{sound}**")
            st.write(tip)
            example_row(words, f"hint_{sound.replace('/', '').replace(' ', '')}")
            
else:
    render_chart(make_reference_audio, accent)

st.divider()
st.caption("English Pronunciation Trainer · Reference audio by Google Translate TTS · British transcriptions from CUBE where available")
