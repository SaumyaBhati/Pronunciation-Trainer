"""Experimental wav2vec 2.0 + DTW pronunciation similarity scorer.

This measures acoustic representation similarity, NOT validated pronunciation
correctness and NOT phoneme-level error detection.
"""
from functools import lru_cache

import librosa
import numpy as np
import torch
from transformers import AutoFeatureExtractor, Wav2Vec2Model

SR = 16000
# Provisional thresholds: calibrate with real recordings; not scientific standards.
LOW, HIGH = 0.15, 0.80
MODEL_NAME = "facebook/wav2vec2-base"


@lru_cache(maxsize=1)
def load_wav2vec2():
    """Download (on first use), load, and cache the pretrained model."""
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    extractor = AutoFeatureExtractor.from_pretrained(MODEL_NAME)
    model = Wav2Vec2Model.from_pretrained(MODEL_NAME)
    model.to(device)
    model.eval()
    return extractor, model, device


def load_audio(src):
    """Load a path or file-like object as 16 kHz mono float audio."""
    y, _ = librosa.load(src, sr=SR, mono=True)
    return np.asarray(y, dtype=np.float32)


def check_recording(y):
    duration = len(y) / SR
    peak = float(np.max(np.abs(y))) if len(y) else 0.0
    info = {"duration": duration, "peak": peak}
    if len(y) == 0 or peak < 0.02:
        return False, ("No sound was captured: check microphone permission "
                       "and the input device."), info
    trimmed, _ = librosa.effects.trim(y, top_db=25)
    if len(trimmed) < int(0.25 * SR):
        return False, "The recording is too short. Say the whole word clearly and try again.", info
    return True, "OK", info


def trim_audio(y):
    trimmed, _ = librosa.effects.trim(y, top_db=25)
    return trimmed.astype(np.float32)


def wav2vec2_features(y):
    """Extract last-layer wav2vec 2.0 representations as (features, frames)."""
    if len(y) < int(0.25 * SR):
        raise ValueError("Audio is too short for wav2vec 2.0 feature extraction.")
    extractor, model, device = load_wav2vec2()
    inputs = extractor(y, sampling_rate=SR, return_tensors="pt", padding=False)
    with torch.inference_mode():
        output = model(inputs.input_values.to(device))
    return output.last_hidden_state.squeeze(0).float().cpu().numpy().T.astype(np.float32)


def dtw_distance(a, b):
    """Average cosine distance along the optimal DTW alignment path."""
    D, wp = librosa.sequence.dtw(X=a, Y=b, metric="cosine")
    return float(D[-1, -1] / max(len(wp), 1))


def distance_to_score(dist, low=LOW, high=HIGH):
    if high <= low:
        raise ValueError("HIGH must be greater than LOW.")
    score = 100.0 * (1.0 - (float(dist) - low) / (high - low))
    return int(max(0, min(100, round(score))))


def score_attempt(learner_src, reference_src, low=LOW, high=HIGH):
    """Return keys compatible with the existing app.py."""
    y = load_audio(learner_src)
    ok, msg, info = check_recording(y)
    if not ok:
        return {"ok": False, "message": msg, "score": None,
                "distance": None, **info}

    learner = trim_audio(y)
    reference = trim_audio(load_audio(reference_src))
    if len(reference) < int(0.25 * SR):
        return {"ok": False, "message": "Reference audio is too short.",
                "score": None, "distance": None, **info}

    learner_features = wav2vec2_features(learner)
    reference_features = wav2vec2_features(reference)
    distance = dtw_distance(learner_features, reference_features)
    return {"ok": True, "message": "OK",
            "score": distance_to_score(distance, low, high),
            "distance": distance, **info}
