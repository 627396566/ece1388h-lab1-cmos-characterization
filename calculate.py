"""Calculate effective RC values and noise margins from synthetic examples."""
import csv
from pathlib import Path
from statistics import mean

DATA = Path(__file__).resolve().parent / "examples"


def read_table(name):
    with (DATA / name).open(newline="") as stream:
        return list(csv.DictReader(stream))


print("Synthetic teaching example")
edges = read_table("delay.csv")
cg = mean(float(row["matched_load_fF"]) for row in edges)
print(f"Effective input capacitance: {cg:.3f} fF")
for row in edges:
    edge = row["output_edge"]
    device = {"rise": "P", "fall": "N"}[edge]
    mismatch = float(row["capacitor_delay_ps"]) - float(row["gate_delay_ps"])
    delta = float(row["fo4_delay_ps"]) - float(row["fo3_delay_ps"])
    # One ps per fF equals 1000 ohms.
    print(f"{edge}: mismatch {mismatch:+.4f} ps, R{device} = {1000 * delta / cg:.1f} ohm")

print("\nView          NML (mV)   NMH (mV)   Gap (mV)")
for row in read_table("transfer.csv"):
    low = 1000 * (float(row["vil_V"]) - float(row["vol_V"]))
    high = 1000 * (float(row["voh_V"]) - float(row["vih_V"]))
    print(f"{row['view']:<12} {low:9.4f} {high:10.4f} {abs(low-high):10.4f}")
