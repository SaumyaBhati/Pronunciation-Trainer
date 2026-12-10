import io
import re
from functools import lru_cache
from difflib import SequenceMatcher

import numpy as np
import soundfile as sf
import torch
from scipy.signal import resample_poly
from transformers import AutoProcessor, AutoModelForCTC


MODEL_NAME = "facebook/wav2vec2-lv-60-espeak-cv-ft"
SAMPLE_RATE = 16000


@lru_cache(maxsize=1)
def load_phoneme_model():
    """Load and cache the pretrained phoneme recognition model."""

    processor = AutoProcessor.from_pretrained(MODEL_NAME)
    model = AutoModelForCTC.from_pretrained(MODEL_NAME)

    model.eval()
    model.to("cpu")

    return processor, model


def recognize_phonemes(audio):
    """
    Convert recorded audio into a sequence of predicted phonemes.

    Accepts a file-like audio object containing WAV audio.
    Returns a list of phoneme symbols.
    """

    if hasattr(audio, "seek"):
        audio.seek(0)

    audio_array, sample_rate = sf.read(
        audio,
        dtype="float32"
    )

    # Convert stereo to mono.
    if audio_array.ndim == 2:
        audio_array = np.mean(audio_array, axis=1)

    if len(audio_array) == 0:
        raise ValueError("The recording is empty.")

    # Resample to the model's required 16 kHz.
    if sample_rate != SAMPLE_RATE:
        audio_array = resample_poly(
            audio_array,
            SAMPLE_RATE,
            sample_rate
        ).astype(np.float32)

    # Avoid processing silent recordings.
    if np.max(np.abs(audio_array)) < 0.001:
        raise ValueError("The recording is too quiet or silent.")

    processor, model = load_phoneme_model()

    inputs = processor(
        audio_array,
        sampling_rate=SAMPLE_RATE,
        return_tensors="pt",
        padding=True
    )

    with torch.inference_mode():
        logits = model(inputs.input_values).logits

    predicted_ids = torch.argmax(logits, dim=-1)

    transcription = processor.batch_decode(
        predicted_ids
    )[0].strip()

    # The model outputs phonetic labels separated by spaces.
    phonemes = transcription.split()

    if not phonemes:
        raise ValueError(
            "The model could not identify any phonemes."
        )

    return phonemes


def ipa_to_phonemes(ipa, processor):
    """
    Convert an IPA transcription into model-compatible
    phoneme tokens using the model vocabulary.
    """

    # Remove IPA delimiters, stress marks and syllable separators.
    cleaned = ipa.strip()

    cleaned = re.sub(r"[/\[\]]", "", cleaned)
    cleaned = cleaned.replace("ˈ", "")
    cleaned = cleaned.replace("ˌ", "")
    cleaned = cleaned.replace(".", "")
    cleaned = cleaned.replace(" ", "")

    vocab = processor.tokenizer.get_vocab()

    # Exclude special tokens and the CTC word delimiter.
    tokens = [
        token for token in vocab
        if token != "|"
        and not token.startswith("<")
        and not token.endswith(">")
    ]

    # Longest-match-first handles multi-character phonemes.
    tokens.sort(key=len, reverse=True)

    result = []
    position = 0

    while position < len(cleaned):
        match = None

        for token in tokens:
            if cleaned.startswith(token, position):
                match = token
                break

        if match is None:
            raise ValueError(
                f"Cannot match IPA symbol near: "
                f"{cleaned[position:]}. "
                "The expected transcription may use "
                "a symbol not supported by the model."
            )

        result.append(match)
        position += len(match)

    return result


def compare_phonemes(expected, detected):
    """
    Compare expected IPA phonemes against detected
    phonemes using sequence alignment.
    """

    processor, _ = load_phoneme_model()

    expected_tokens = ipa_to_phonemes(
        expected,
        processor
    )

    detected_tokens = list(detected)

    matcher = SequenceMatcher(
        None,
        expected_tokens,
        detected_tokens,
        autojunk=False
    )

    results = []

    for tag, i1, i2, j1, j2 in matcher.get_opcodes():

        if tag == "equal":
            for a, b in zip(
                expected_tokens[i1:i2],
                detected_tokens[j1:j2]
            ):
                results.append({
                    "expected": a,
                    "detected": b,
                    "status": "correct"
                })

        elif tag == "replace":

            expected_part = expected_tokens[i1:i2]
            detected_part = detected_tokens[j1:j2]

            paired = min(
                len(expected_part),
                len(detected_part)
            )

            for i in range(paired):
                results.append({
                    "expected": expected_part[i],
                    "detected": detected_part[i],
                    "status": "substitution"
                })

            for a in expected_part[paired:]:
                results.append({
                    "expected": a,
                    "detected": None,
                    "status": "omission"
                })

            for b in detected_part[paired:]:
                results.append({
                    "expected": None,
                    "detected": b,
                    "status": "insertion"
                })

        elif tag == "delete":

            for a in expected_tokens[i1:i2]:
                results.append({
                    "expected": a,
                    "detected": None,
                    "status": "omission"
                })

        elif tag == "insert":

            for b in detected_tokens[j1:j2]:
                results.append({
                    "expected": None,
                    "detected": b,
                    "status": "insertion"
                })

    return results
