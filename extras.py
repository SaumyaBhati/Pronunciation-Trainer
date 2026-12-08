"""Extra learning content. Existing content.py IPA is left untouched."""

# Existing minimal pairs and examples retained from the supplied project.
PAIRS = [
    ("/v/ and /w/", "vet", "wet", "Keep the upper teeth on the lower lip for /v/. Round the lips for /w/ without tooth–lip contact."),
    ("/v/ and /w/", "vine", "wine", "The first sound changes; the rest of the word stays the same."),
    ("/θ/ and /ð/", "think", "this", "Both use a dental fricative position. /θ/ is voiceless; /ð/ is voiced."),
    ("/ʤ/, /z/ and /ʒ/", "page", "pays", "Compare the stop-plus-friction release in /ʤ/ with continuous friction in /z/."),
    ("/ɛ/, /a/ and /ɑ/", "dress", "trap", "Notice the difference in jaw opening and vowel quality."),
]

# Author-supplied transcriptions retained verbatim.
STRESS = [
    ("politics", "/pʰɔ́l.ɪ.tʰɪks/"),
    ("political", "/pʰə.lɪ́tʰ.ɪ.kʰəl/"),
    ("politician", "/pʰɔ́l.ɪ.tɪ́ʃ.ən/"),
]

# Provisional weak-form transcriptions from the supplied file; verify against CUBE.
WEAK = [
    ("and", "/a n d/", "/ə n/", "bread and butter"),
    ("can", "/k a n/", "/k ə n/", "I can swim"),
    ("of", "/ɔ v/", "/ə v/", "a cup of tea"),
    ("to", "/t u/", "/t ə/", "going to school"),
    ("at", "/a t/", "/ə t/", "look at me"),
    ("was", "/w ɔ z/", "/w ə z/", "it was late"),
]

ASPIRATION = [
    ("pin", "/pʰ ɪ́ n/", "spin", "/s p ɪ́ n/"),
    ("top", "/tʰ ɔ́ p/", "stop", "/s t ɔ́ p/"),
    ("kill", "/kʰ ɪ́ l/", "skill", "/s k ɪ́ l/"),
]

ED_RULES = [
    ("/ɪ d/", "after /t/ or /d/", ["wanted", "needed", "ended"]),
    ("/t/", "after a voiceless sound (/p k f s ʃ tʃ θ/)", ["helped", "washed", "stopped"]),
    ("/d/", "after a voiced sound (all other cases)", ["played", "cleaned", "stayed"]),
]

HINTS = [
    ("/θ/ and /ð/", "Use Hindi त and द (/t̪/, /d̪/) only as a starting point: keep the tongue lightly at the teeth and let air continue flowing. /θ/ is voiceless; /ð/ is voiced.", ["think", "this"]),
    ("/v/", "For English /v/, place the upper teeth against the lower lip and push air through while voicing.", ["very", "vine"]),
    ("/w/", "Start with rounded lips, without tooth contact, then glide into the next vowel.", ["wet", "wine"]),
    ("/t d/", "English /t, d/ are alveolar: place the tongue at the ridge behind the upper teeth, not curled back as for retroflex stops.", ["tea", "dog"]),
    ("/ʒ/", "Begin near the tongue position for /ʃ/ and add voicing while maintaining continuous friction.", ["pleasure", "vision"]),
]

# Added examples use ordinary spellings and audio; no new IPA transcriptions are asserted.
VOWEL_GLIDES = [
    ("FACE", "/ɛj/", "A closing diphthong: begin near /ɛ/ and glide towards /j/ within one syllable.", ["face", "day", "name", "late"], "Keep it as one moving vowel, not two syllables."),
    ("GOAT", "/əw/", "A closing diphthong: begin near a central vowel and glide towards /w/ within one syllable.", ["goat", "go", "home", "show"], "Let the lips round as the glide develops; avoid a separate extra syllable."),
]

RETROFLEX_NOTES = [
    ("Alveolar /t, d/", "Touch the tongue tip or blade to the alveolar ridge just behind the upper front teeth. Keep the tongue tip forward.", ["tea", "two", "day", "do"]),
    ("Retroflex /ʈ, ɖ/", "For comparison, retract or curl the tongue tip farther back. Do not carry this tongue position into English alveolar /t, d/.", ["ट", "ड"]),
]

CLUSTER_GROUPS = [
    ("Initial /sp/", ["spin", "speak", "sport"], "Move directly from /s/ into /p/; do not insert a vowel before the cluster."),
    ("Initial /st/", ["stop", "stay", "stone"], "Keep /s/ and /t/ together at the beginning of the word."),
    ("Initial /sk/", ["skill", "school", "sky"], "Move directly from /s/ to /k/ without an extra initial vowel."),
    ("Final /lm/", ["film", "helm", "realm"], "Finish with the lateral /l/ followed by /m/, without adding a vowel between them."),
]
