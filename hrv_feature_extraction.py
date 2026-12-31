"""Beat timing for clean, upright, single-channel waveforms."""
import numpy as np
from scipy.signal import find_peaks
from ecg_preprocessing import bandpass_filter


def analyze(signal, fs):
    filtered = bandpass_filter(signal, fs)
    scale = np.percentile(filtered, 99) - np.median(filtered)
    peaks, _ = find_peaks(filtered, distance=.30 * fs, prominence=.65 * scale,
                          height=np.median(filtered) + .6 * scale)
    rr = np.diff(peaks) * 1000.0 / fs
    return filtered, peaks, rr, summarize(rr)


def summarize(rr):
    rr = np.asarray(rr, dtype=float)
    if rr.size < 3 or not np.isfinite(rr).all() or np.any((rr < 300) | (rr > 2000)):
        raise ValueError("Inspect peak detection: need >=3 intervals within 300–2000 ms")
    return {"Mean rate (bpm)": 60000 / rr.mean(), "SDRR (ms)": rr.std(ddof=1),
            "RMSSD (ms)": np.sqrt(np.mean(np.diff(rr)**2))}
