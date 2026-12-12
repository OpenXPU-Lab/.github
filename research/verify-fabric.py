# SPDX-License-Identifier: MIT
"""Recompute the published 128 MiB KL1 HBM observations."""
import csv
from pathlib import Path
from statistics import median


def main():
    size = 128 * 1024 * 1024
    routes = {"pd0-to-pd1": size, "pd1-to-pd0": size, "duplex": 2 * size}
    measured = {direction: [] for direction in routes}
    with Path(__file__).with_name("fabric128.csv").open(encoding="utf-8", newline="") as source:
        for item in csv.DictReader(source):
            direction = item["direction"]
            expected_payload = routes[direction]
            if item["source_tier"] != "HBM" or item["destination_tier"] != "HBM":
                raise ValueError("unexpected allocation tier")
            if int(item["payload_bytes"]) != expected_payload:
                raise ValueError("unexpected payload size")
            elapsed = int(item["wall_ns"])
            if elapsed <= 0 or int(item["round"]) != len(measured[direction]):
                raise ValueError("unexpected duration or round order")
            # One byte per nanosecond equals one decimal GB/s.
            measured[direction].append(expected_payload / elapsed)
    for direction, samples in measured.items():
        if len(samples) != 3:
            raise ValueError(f"expected three rounds for {direction}")
        print(f"{direction}: median {median(samples):.2f} GB/s, range {min(samples):.2f}–{max(samples):.2f}")


if __name__ == "__main__":
    main()
