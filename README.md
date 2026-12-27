# CMOS inverter characterization

**English** · [简体中文](README.zh-CN.md) · [MIT License](LICENSE)

ECE1388H · Lab 1

How do you estimate an inverter’s effective resistance from two delay measurements? This example uses a change in fanout to separate the delay of one extra load from the delay shared by both measurements. It also compares low and high noise margins.

**All numerical inputs are synthetic.** The examples illustrate the calculations without using a process model or experimental data.

## Run the example

Use Python 3.8 or later. The script uses only the standard library.

```sh
python3 calculate.py
```

## Estimate capacitance and resistance

The [delay table](examples/delay.csv) describes two experiments.

1. Match the gate load with an adjustable capacitor for each output edge. Average the two matching loads. Here, (2.5 + 1.5) / 2 gives **2.0 fF**. The script also prints the residual delay mismatch.
2. Compare fanouts of three and four. The extra load is one input capacitance. In this simple model, effective resistance equals the delay increase divided by that capacitance.

| Output edge | Fanout 3 | Fanout 4 | Difference | Effective resistance |
| --- | ---: | ---: | ---: | ---: |
| Rising | 18 ps | 22 ps | 4 ps | 2.0 kΩ, pull-up |
| Falling | 14 ps | 17 ps | 3 ps | 1.5 kΩ, pull-down |

## Compare noise margins

On an inverter transfer curve, the two points with slope −1 define the input limits VIL and VIH. Read VOH at VIL and VOL at VIH. The [example table](examples/transfer.csv) gives these four voltages for each case.

| Case | Low margin (VIL − VOL) | High margin (VOH − VIH) | Absolute gap |
| --- | ---: | ---: | ---: |
| Initial | 250 mV | 350 mV | 100 mV |
| Balanced | 300 mV | 300 mV | 0 mV |
| Shifted | 290 mV | 270 mV | 20 mV |

The smaller margin sets the tolerance to noise of either polarity. The balanced case has the largest minimum margin in this example.

[Source code](calculate.py) · [MIT License](LICENSE)
