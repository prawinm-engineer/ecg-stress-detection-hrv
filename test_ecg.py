import unittest
from io import BytesIO
from capture import read_frames
from stress_classification import stress_band
import numpy as np
from ecg_preprocessing import simulate
from hrv_feature_extraction import analyze, summarize


class TimingTests(unittest.TestCase):
    def test_timing(self):
        for fs in (200, 250, 500):
            x, expected = simulate(fs)
            peaks = analyze(x, fs)[1]
            np.testing.assert_allclose(peaks / fs, expected, atol=.009)

    def test_units(self):
        values = summarize([800, 900, 800])
        self.assertAlmostEqual(values["RMSSD (ms)"], 100)
        self.assertAlmostEqual(values["Mean rate (bpm)"], 72)

    def test_bad_inputs(self):
        for x in [np.zeros(2000), np.full(2000, np.nan), np.arange(50)]:
            with self.assertRaises(ValueError):
                analyze(x, 250)
        with self.assertRaises(ValueError):
            summarize([800, 800, 3100])

    def test_capture(self):
        np.testing.assert_array_equal(read_frames(BytesIO(b"8,512\n9,514\n"), 2), [512, 514])
        for data in (b"8,512\n10,514\n", b"1,-1\n", b"", b"OVERRUN\n"):
            with self.assertRaises(ValueError):
                read_frames(BytesIO(data), 2)

    def test_thresholds(self):
        for sd, rmssd, band in [(49, 29, "high"), (50, 29, "moderate"),
                                 (49, 30, "moderate"), (100, 30, "low"), (40, 50, "low")]:
            self.assertEqual(stress_band({"SDRR (ms)": sd, "RMSSD (ms)": rmssd}), band)
