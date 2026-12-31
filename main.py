"""Run an offline analysis and export a figure and beat table."""
import argparse
import json
from capture import capture
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
from ecg_preprocessing import simulate
from hrv_feature_extraction import analyze
from stress_classification import compare, stress_band


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    inputs = parser.add_mutually_exclusive_group()
    inputs.add_argument("--port", help="Serial device, e.g. COM3")
    inputs.add_argument("--csv", type=Path, help="Single numeric column without header")
    parser.add_argument("--fs", type=int, default=None)
    parser.add_argument("--baseline", type=Path, help="Reference CSV at same sampling rate")
    parser.add_argument("--seconds", type=int, default=30, help="Capture duration")
    parser.add_argument("--out", type=Path, default=Path("outputs"))
    args = parser.parse_args()
    try:
        run(args)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))


def run(args):
    demo = not (args.csv or args.port)
    if args.baseline and demo:
        raise ValueError("Supply --csv or --port with --baseline")
    if args.csv and not args.fs:
        raise ValueError("Provide --fs for CSV input")
    if args.port and (args.fs not in (None, 200) or args.seconds < 5):
        raise ValueError("Serial capture requires 200 Hz and at least 5 seconds")
    fs = args.fs if args.fs is not None else (200 if args.port else 250)
    if not 100 <= fs <= 4000:
        raise ValueError("Use 100–4000 Hz")
    if args.port:
        x = capture(args.port, args.seconds)
        source = "Serial capture"
    elif args.csv:
        x = np.loadtxt(args.csv, delimiter=",", ndmin=2)
        if x.shape[1] != 1:
            raise ValueError("Expected one column")
        x = x[:, 0]
        source = "Local file"
    else:
        x = simulate(fs, .025)[0]
        source = "Synthetic demo"
    y, peaks, rr, stats = analyze(x, fs)
    out = args.out
    out.mkdir(exist_ok=True, parents=True)
    summary = dict(source=source, fs_hz=fs, peaks=len(peaks), metrics=stats,
                   experimental_stress_band=stress_band(stats))
    if args.baseline or demo:
        base = np.loadtxt(args.baseline, delimiter=",") if args.baseline else simulate(fs)[0]
        _, bp, br, ref = analyze(base, fs)
        summary["reference"] = ref
        print(compare(stats, ref))
    np.savetxt(out / "signal.csv", x, fmt="%.10g")
    np.savetxt(out / "beats.csv", np.c_[peaks[1:] / fs, rr], delimiter=",",
               header="end_seconds,rr_ms", comments="", fmt="%.4f")
    fig, (top, bottom) = plt.subplots(2, figsize=(11, 5.5), layout="constrained")
    fig.suptitle(source + "   /   " + "     ".join(f"{k}  {v:.1f}" for k, v in stats.items()),
                 fontsize=13, weight="bold", color="#183955")
    for ax in (top, bottom):
        ax.spines[["top", "right"]].set_visible(False)
        ax.grid(alpha=.13)
    timing = np.arange(x.size) / fs
    top.plot(timing, y, color="#087e81", lw=1.3)
    top.scatter(peaks / fs, y[peaks], color="#db592b", s=20, zorder=3)
    top.set(xlabel="Time (s)  •  detected peaks in orange", ylabel="Filtered amplitude",
            xlim=(0, min(8, timing[-1])))
    bottom.plot(peaks[1:] / fs, rr, ".-", color="#244b83", label="Current")
    if args.baseline or demo:
        bottom.plot(bp[1:] / fs, br, ".-", color="#d7742b", label="Reference")
        bottom.legend(loc="upper right")
    bottom.set(xlabel="Beat end (s)", ylabel="RR interval (ms)")
    fig.savefig(out / "report.png", dpi=150)
    (out / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf8")
    print(f"{source} | {len(peaks)} peaks | {fs} Hz")
    for key, value in stats.items():
        print(f"{key:<20} {value:7.2f}")
    print(f"Experimental stress band: {stress_band(stats)} (unvalidated)")
    print(f"Results: {out}")
    plt.close(fig)


if __name__ == "__main__":
    main()
