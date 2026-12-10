"""Interactive phoneme chart: press a symbol to hear its example WORD.

Vowels and diphthongs follow G. Lindsey, "The British English vowel system"
(englishspeechservices.com/blog/british-vowels/), with his lexical-set keywords.
Entries are (symbol, example word, letters to underline, lexical set).
Consonants use standard symbols (the article covers vowels only).
"""
import streamlit as st

SHORT_VOWELS = [
    ("ɪ", "kit", "i", "KIT"), ("ɛ", "dress", "e", "DRESS"), ("a", "trap", "a", "TRAP"),
    ("ɔ", "lot", "o", "LOT"), ("ɵ", "foot", "oo", "FOOT"),
    ("ə", "about", "a", "commA"), ("ə", "cup", "u", "STRUT"),
]
LONG_VOWELS = [
    ("ɑː", "start", "ar", "START"), ("oː", "north", "or", "NORTH"), ("ɛː", "square", "are", "SQUARE"),
    ("əː", "nurse", "ur", "NURSE"), ("ɪː", "near", "ear", "NEAR"), ("ɵː", "cure", "ure", "PURE"),
]
DIPHTHONGS = [
    ("ɪj", "meet", "ee", "FLEECE"), ("ɛj", "day", "ay", "FACE"), ("ɑj", "time", "i", "PRICE"),
    ("oj", "boy", "oy", "CHOICE"), ("əw", "road", "oa", "GOAT"), ("aw", "now", "ow", "MOUTH"),
    ("ɵw", "too", "oo", "GOOSE"),
]
CONSONANTS = [
    ("p", "power", "p", ""), ("b", "web", "b", ""), ("t", "tea", "t", ""), ("d", "dog", "d", ""),
    ("k", "cat", "c", ""), ("g", "go", "g", ""), ("tʃ", "teacher", "ch", ""), ("ʤ", "large", "ge", ""),
    ("f", "fish", "f", ""), ("v", "very", "v", ""), ("θ", "think", "th", ""), ("ð", "this", "th", ""),
    ("s", "sun", "s", ""), ("z", "zoo", "z", ""), ("ʃ", "ship", "sh", ""), ("ʒ", "pleasure", "s", ""),
    ("h", "hat", "h", ""), ("m", "man", "m", ""), ("n", "net", "n", ""), ("ŋ", "sing", "ng", ""),
    ("l", "leg", "l", ""), ("r", "red", "r", ""), ("j", "yes", "y", ""), ("w", "wet", "w", ""),
]
GROUPS = [("Short vowels", SHORT_VOWELS), ("Long vowels", LONG_VOWELS),
          ("Diphthongs", DIPHTHONGS), ("Consonants", CONSONANTS)]

CSS = """
<style>
.st-key-phoneme_chart [data-testid="stHorizontalBlock"] { flex-direction: row !important; flex-wrap: nowrap !important; gap: .5rem; }
.st-key-phoneme_chart [data-testid="stColumn"] { min-width: 0 !important; flex: 1 1 0 !important; width: 33% !important; text-align: center; }
.st-key-phoneme_chart .stButton > button { width: 100%; min-height: 3.2rem; border-radius: 50px; font-size: 1.5rem;
    font-family: 'DejaVu Sans','Arial Unicode MS',sans-serif; }
.pc-word { text-align: center; margin: .15rem 0 .8rem 0; font-size: 1.05rem; line-height: 1.2; }
.pc-word u { text-decoration-color: #4c8bf5; text-decoration-thickness: 2px; }
.pc-set { display: block; font-size: .7rem; opacity: .65; letter-spacing: .06em; }
.pc-card { border: 1px solid rgba(128,128,128,.4); border-left: 4px solid #4c8bf5; background: rgba(128,128,128,.15); color: inherit; padding: .8rem 1rem; margin: .5rem 0 1rem 0; }
.pc-sym { font-family: 'DejaVu Sans','Arial Unicode MS',sans-serif; font-size: 2.4rem; }
</style>
"""


def _underline(word, part):
    return word.replace(part, f"<u>{part}</u>", 1) if part in word else word


def _select(entry):
    st.session_state["chart_sel"] = entry


def render_chart(make_audio, accent):
    """make_audio(text, accent) -> mp3 bytes (the app's cached make_reference_audio)."""
    st.markdown(CSS, unsafe_allow_html=True)
    st.header("Phoneme chart")
    st.write("Press a symbol to hear an example word. The underlined letters show how the sound is spelt.")
    st.caption(f"Voice: {accent}. The audio says the word; it does not say the isolated sound. "
               "Vowel symbols and keywords follow Lindsey’s description of Standard Southern British.")
    st.session_state.setdefault("chart_sel", SHORT_VOWELS[0])
    symbol, word, part, lexset = st.session_state["chart_sel"]

    label = f"<span style='font-size:.8rem;opacity:.65'>　{lexset}</span>" if lexset else ""
    st.markdown(f"<div class='pc-card'><span class='pc-sym'>/{symbol}/</span>　　"
                f"<span style='font-size:1.4rem'>{_underline(word, part)}</span>{label}</div>", unsafe_allow_html=True)
    try:
        audio = make_audio(word, accent)
        try:
            st.audio(audio, format="audio/mp3", autoplay=True)
        except TypeError:  # older Streamlit without autoplay
            st.audio(audio, format="audio/mp3")
    except Exception as exc:
        st.error(f"Could not fetch audio: {exc}")

    with st.container(key="phoneme_chart"):
        for title, items in GROUPS:
            st.subheader(title)
            for start in range(0, len(items), 3):
                cols = st.columns(3)
                for col, entry in zip(cols, items[start:start + 3]):
                    sym, w, p, ls = entry
                    with col:
                        st.button(sym, key=f"chart_{title}_{sym}_{w}", on_click=_select, args=(entry,))
                        tag = f"<span class='pc-set'>{ls}</span>" if ls else ""
                        st.markdown(f"<div class='pc-word'>{_underline(w, p)}{tag}</div>", unsafe_allow_html=True)
