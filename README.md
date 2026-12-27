# CMOS inverter characterization

**English** · [简体中文](README.zh-CN.md) · [MIT License](LICENSE)

ECE1388H · Lab 1

The same two transistors determine how fast an inverter switches and how much noise it can tolerate. This lab examines both effects with a matched-load test, a fanout comparison and a DC transfer curve.

![A complementary MOS inverter and two identical drivers that compare an inverter input with an adjustable capacitor](docs/inverter-test.svg)

A low input turns on the PMOS and charges the output toward VDD. A high input turns on the NMOS and discharges the output toward VSS. The two paths can have different effective resistances.

**The circuit shows the test method. All numerical examples use synthetic data.**

## Run the example

Use Python 3.8 or later. The script uses only the standard library.

```sh
python3 calculate.py
```

## From device current to inverter behavior

Two DC sweeps answer different questions. Sweep the drain voltage at several fixed gate voltages to compare drive current. Sweep the gate voltage at a fixed drain voltage to examine turn-on and leakage. A logarithmic current scale makes the low-current region easier to read.

In the inverter, the two gates share the same input. A DC sweep of that input gives the voltage transfer curve used for the noise margins below.

## Estimate capacitance and resistance

In the [test circuit](docs/inverter-test.svg), node C drives two identical inverters. Node D drives another inverter. Node G drives a test capacitor. Use the same voltage threshold to time both branches, from C to D and from C to G.

The [delay table](examples/delay.csv) describes two experiments.

1. Match the gate load with an adjustable capacitor for each output edge. Average the two matching loads. Here, (2.5 + 1.5) / 2 gives **2.0 fF**. The script also prints the residual delay mismatch.
2. Compare fanouts of three and four. The extra load is one input capacitance. In this simple model, effective resistance equals the delay increase divided by that capacitance.

| Output edge | Fanout 3 | Fanout 4 | Difference | Effective resistance |
| --- | ---: | ---: | ---: | ---: |
| Rising | 18 ps | 22 ps | 4 ps | 2.0 kΩ, pull-up |
| Falling | 14 ps | 17 ps | 3 ps | 1.5 kΩ, pull-down |

The first row gives the pull-up resistance. The rising delay increases by 4 ps for one additional 2 fF load. Dividing 4 ps by 2 fF gives 2 kΩ. This estimate applies to the two load points in the example.

## Compare noise margins

On an inverter transfer curve, the two points with slope −1 define the input limits VIL and VIH. Read VOH at VIL and VOL at VIH. The [example table](examples/transfer.csv) gives these four voltages for each case.

| Case | Low margin (VIL − VOL) | High margin (VOH − VIH) | Absolute gap |
| --- | ---: | ---: | ---: |
| Initial | 250 mV | 350 mV | 100 mV |
| Balanced | 300 mV | 300 mV | 0 mV |
| Shifted | 290 mV | 270 mV | 20 mV |

The smaller margin sets the tolerance to noise of either polarity. The balanced case has the largest minimum margin in this example.

[Source code](calculate.py) · [MIT License](LICENSE)
