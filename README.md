# ECG stress analysis with heart rate variability

A terminal application for comparing beat timing across two single-channel ECG recordings. Run a synthetic experiment, replay a CSV or capture a bench signal from an Arduino Uno.

![Filtered synthetic ECG with R-peaks and an interval comparison](docs/demo.png)

**Same average rate, different variability.** Both simulated signals have a beat roughly every 800 ms. The blue trace varies less from beat to beat than the orange reference. The difference in RMSSD is −53.5 ms.

## Run the experiment

From the repository root with Python 3.11 or 3.12, activate a virtual environment and run

```sh
python -m pip install -r requirements.txt
python main.py
```

The 30-second demo uses a fixed noise seed. No hardware or dataset is required.

```text
RMSSD change vs reference: -53.5 ms
Synthetic demo | 35 peaks | 250 Hz
Mean rate (bpm)        74.97
SDRR (ms)              17.95
RMSSD (ms)             24.20
Experimental stress band: high (unvalidated)
Results: outputs
```

## Signal path

```mermaid
flowchart TD
    A[Synthetic ECG] --> D[0.5–40 Hz bandpass]
    B[CSV recording] --> D
    C[Arduino capture] --> D
    D --> E[Locate upright R-peaks]
    E --> F{Valid RR intervals?}
    F -->|No| G[Stop and inspect input]
    F -->|Yes| H[Calculate rate, SDRR and RMSSD]
    H --> I[Apply experimental stress rule]
    H --> J[Compare with optional reference]
    I --> K[Terminal and files]
    J --> K
```

## Analyse a recording

Use one amplitude per line without a header, timestamps or missing samples. Supply the sampling frequency in Hz. The optional baseline must use the same frequency. Choose recordings of similar length under comparable conditions.

```sh
python main.py --csv outputs/signal.csv --fs 250 --out replay
python main.py --csv data/task.csv --baseline data/rest.csv --fs 200 --out comparison
```

Each run writes four files. Use a fresh output directory to retain previous results.

| File | Contents |
| --- | --- |
| `signal.csv` | Input samples for replay |
| `beats.csv` | Time of the second peak in each pair and interval in milliseconds |
| `summary.json` | Source, sampling rate, peak count, metrics, band and optional reference metrics |
| `report.png` | First eight seconds of filtered ECG and the full RR series |

## Bench capture

Use an ECG simulator for bench testing. Keep the USB-connected prototype off human subjects.

| AD8232 output | Arduino Uno |
| --- | --- |
| OUTPUT | A0 |
| LO+ | D10 |
| LO− | D11 |

Open [ecg_acquisition.ino](arduino/ecg_acquisition.ino) in the Arduino IDE, accepting the matching sketch folder if prompted. Upload it, close Serial Monitor and replace COM3 with the board's port.

```sh
python -m pip install -r requirements-serial.txt
python main.py --port COM3 --seconds 30 --out bench
```

The sketch targets 200 Hz and transmits numbered ADC samples at 115200 baud. Analysis starts after capture. A missing frame, timeout, lead-off flag or sampling overrun stops the run.

## How to interpret the results

The zero-phase Butterworth filter runs forwards and backwards. The detector uses peak height, prominence and a minimum separation of 300 ms. Inspect the orange markers before interpreting the summary. Inputs need at least five seconds, four detected peaks and intervals between 300 and 2000 ms. These checks cannot rule out noise or missed beats.

- **Mean rate** divides 60,000 by the average RR interval in milliseconds.
- **SDRR** measures the sample standard deviation of the detected intervals. The detector does not classify normal beats.
- **RMSSD** measures the root mean square of successive interval differences.

The following teaching rule uses the first matching row. A baseline changes the comparison only.

| Experimental band | SDRR | RMSSD |
| --- | --- | --- |
| High | < 50 ms | < 30 ms |
| Moderate | < 100 ms | < 50 ms |
| Low | All remaining combinations | |

The thresholds are illustrative and have no validated stress labels behind them. The demo deliberately changes beat timing. Its output cannot establish psychological stress or support clinical decisions.

## Verification

Run `python -m unittest -v` to check synthetic peak timing at 200, 250 and 500 Hz, metric units, invalid inputs, serial frame integrity and rule boundaries. Physical acquisition and classification accuracy require separate evaluation.

---

**[Prawin M](https://github.com/prawinm-engineer)** · Project developer and maintainer  
Biomedical Engineering · PSG College of Technology
