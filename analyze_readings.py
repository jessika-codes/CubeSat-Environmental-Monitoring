#!/usr/bin/env python3
"""Summarize CubeSat prototype sensor readings from a CSV file."""

import csv
import sys
from pathlib import Path

REQUIRED = ("site", "temperature", "humidity", "co", "air_quality")


def main():
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python analysis/analyze_readings.py path/to/readings.csv")

    csv_path = Path(sys.argv[1])
    if not csv_path.is_file():
        raise SystemExit(f"CSV file not found: {csv_path}")

    grouped = {}
    with csv_path.open("r", newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        missing = [name for name in REQUIRED if name not in (reader.fieldnames or [])]
        if missing:
            raise SystemExit("Missing required CSV columns: " + ", ".join(missing))

        for line_number, row in enumerate(reader, start=2):
            site = (row.get("site") or "").strip()
            if not site:
                print(f"Skipping line {line_number}: site is blank", file=sys.stderr)
                continue
            try:
                values = {key: float(row[key]) for key in REQUIRED[1:]}
            except (TypeError, ValueError, KeyError):
                print(f"Skipping line {line_number}: invalid or missing numeric value", file=sys.stderr)
                continue
            grouped.setdefault(site, []).append(values)

    if not grouped:
        raise SystemExit("No valid observations found in the CSV file.")

    print("SITE-WISE DESCRIPTIVE SUMMARY")
    for site in sorted(grouped):
        records = grouped[site]
        print(f"\n{site} — {len(records)} observations")
        for variable in REQUIRED[1:]:
            numbers = [record[variable] for record in records]
            mean = sum(numbers) / len(numbers)
            print(
                f"  {variable:12s} mean={mean:.2f}  min={min(numbers):.2f}  "
                f"max={max(numbers):.2f}  first→last={numbers[0]:.2f}→{numbers[-1]:.2f}"
            )

    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("\nInstall matplotlib to generate plots: pip install matplotlib")
        return

    output_dir = Path("results") / "graphs"
    output_dir.mkdir(parents=True, exist_ok=True)
    for variable in REQUIRED[1:]:
        fig, ax = plt.subplots()
        for site in sorted(grouped):
            values = [record[variable] for record in grouped[site]]
            ax.plot(range(1, len(values) + 1), values, marker="o", label=site)
        ax.set_title(f"{variable.replace('_', ' ').title()} by Site (Sample Sequence)")
        ax.set_xlabel("Sample sequence")
        ax.set_ylabel("Recorded instrument value")
        ax.legend(fontsize="small")
        ax.grid(True, alpha=0.3)
        fig.tight_layout()
        fig.savefig(output_dir / f"{variable}_by_site.png", dpi=160)
        plt.close(fig)

    print(f"\nPlots saved in: {output_dir}")
    print("Note: raw CO and air-quality sensor outputs are not calibrated concentrations or a standard AQI.")


if __name__ == "__main__":
    main()
