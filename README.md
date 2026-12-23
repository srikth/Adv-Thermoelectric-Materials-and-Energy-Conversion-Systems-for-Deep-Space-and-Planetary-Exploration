# Advanced Thermoelectric Materials and Energy Conversion Systems for Deep-Space and Planetary Exploration

## Overview

This project develops a computational framework for evaluating thermoelectric materials and segmented thermoelectric energy-conversion systems under temperature conditions relevant to deep-space missions and planetary exploration.

The simulation compares the temperature-dependent thermoelectric figure of merit (\(zT\)) of five materials and investigates the potential efficiency of segmented thermoelectric legs operating across different hot-side and cold-side temperature conditions.

The project explores how material selection, temperature gradients, and thermoelectric segmentation influence energy-conversion performance in space-oriented power-generation scenarios.

## Research Objectives

- Compare thermoelectric material performance across different operating temperatures.
- Investigate temperature-dependent thermoelectric figure of merit (\(zT\)).
- Model thermoelectric conversion efficiency under different thermal gradients.
- Develop a segmented thermoelectric leg model using multiple candidate materials.
- Evaluate energy-conversion scenarios representing deep space, Mars, and Titan.
- Estimate electrical power output under assumed thermal-source and system-loss conditions.

## Thermoelectric Materials

The simulation incorporates five thermoelectric material systems:

| Material | Temperature range (K) | Maximum modelled zT |
|---|---:|---:|
| Bi₂Te₃ | 300–550 | 1.00 |
| PbTe/TAGS | 400–800 | 1.50 |
| Skutterudite | 400–875 | 1.20 |
| Yb₁₄MnSb₁₁ | 600–1275 | 1.20 |
| SiGe | 500–1275 | 0.85 |

The temperature-dependent \(zT\) values are specified as model input data and interpolated numerically between the supplied temperature points.

## Methodology

### 1. Temperature-dependent material modelling

The thermoelectric figure of merit is represented as a function of temperature:

\[
zT=\frac{S^2\sigma T}{\kappa}
\]

where:

- \(S\) = Seebeck coefficient
- \(\sigma\) = Electrical conductivity
- \(T\) = Absolute temperature
- \(\kappa\) = Thermal conductivity

The simulation uses predefined temperature-dependent \(zT\) datasets and linear interpolation to estimate material performance at intermediate temperatures.

### 2. Thermoelectric conversion efficiency

The model calculates maximum conversion efficiency using:

\[
\eta =
\left(1-\frac{T_c}{T_h}\right)
\frac{\sqrt{1+zT}-1}
{\sqrt{1+zT}+\frac{T_c}{T_h}}
\]

where:

- \(T_h\) = Hot-side temperature
- \(T_c\) = Cold-side temperature
- \(zT\) = Average thermoelectric figure of merit

This expression provides an idealized efficiency estimate for a constant average \(zT\).

### 3. Segmented thermoelectric leg modelling

The thermoelectric leg is divided into 400 temperature intervals.

At each interval, the model:

1. Evaluates the temperature-dependent \(zT\) of the available materials.
2. Identifies the material with the highest modelled \(zT\).
3. Calculates the efficiency of that temperature interval.
4. Combines the interval efficiencies to estimate the overall segmented-leg efficiency.

The combined efficiency is calculated as:

\[
\eta_{\mathrm{seg}}
=
1-\prod_{i=1}^{N}(1-\eta_i)
\]

This implementation represents an idealized material-selection strategy. It does not include material compatibility constraints or interface-related losses within individual segments.

### 4. Electrical power estimation

The assumed thermal-source power is:

\[
Q_{\mathrm{heat}}=4400\ \mathrm{W}
\]

The fraction of thermal power passing through the thermoelectric couples is:

\[
f_{\mathrm{TE}}=0.90
\]

The device performance factor is:

\[
f_{\mathrm{device}}=0.80
\]

The estimated electrical output is:

\[
P_{\mathrm{electric}}
=
\eta_{\mathrm{seg}}
\times 0.80
\times 4400
\times 0.90
\]

The same device factor is applied to the individual-material efficiency estimates.

## Planetary and Deep-Space Scenarios

The simulation includes three representative thermal operating scenarios.

| Environment | Hot side (K) | Cold side (K) |
|---|---:|---:|
| Deep space | 1273 | 575 |
| Mars surface | 850 | 450 |
| Titan surface | 850 | 350 |

These are assumed modelling conditions rather than measured environmental operating temperatures or a completed spacecraft thermal design.

## Computational Results

The simulation produces two principal visualizations.

### 1. Thermoelectric material comparison

The first visualization compares the temperature-dependent \(zT\) values of all five material systems.

It illustrates:
- Temperature-dependent material performance.
- Differences between lower- and higher-temperature materials.
- The operating-temperature regions represented by each material dataset.
- Potential material-selection opportunities for segmented thermoelectric systems.

### 2. Segmented thermoelectric efficiency

The second visualization evaluates the modelled efficiency of the segmented thermoelectric leg as a function of hot-side temperature.

Three cold-side conditions are compared:

- 350 K
- 450 K
- 575 K

The plotted results demonstrate how the assumed cold-side temperature influences the calculated conversion efficiency under varying hot-side conditions.

## Technology Stack

- **Python** – Computational implementation.
- **NumPy** – Numerical calculations, interpolation, and temperature discretization.
- **Matplotlib** – Scientific visualization and plotting.

## Project Structure

```text
Adv-Thermoelectric-Materials-and-Energy-Conversion-Systems-for-Deep-Space-and-Planetary-Exploration/
│
├── main.py
├── b2c9983b-124e-4127-8a04-82c218c36256.png
└── README.md
```

## Installation and Execution

### Requirements

```bash
pip install numpy matplotlib
```

### Run the simulation

```bash
python main.py
```

The program calculates and prints the estimated conversion efficiency and electrical power output for the individual material systems and segmented configuration across the defined environments.

It also generates:

```text
thermoelectric_results.png
```

The generated figure contains the material comparison and segmented-leg efficiency plots.

## Model Assumptions and Limitations

The computational framework uses predefined material \(zT\) datasets rather than experimentally measured material properties.

The model also assumes:

- Linear interpolation between specified temperature points.
- Idealized material selection at each temperature interval.
- Constant average-\(zT\) efficiency calculations for individual intervals.
- No explicit thermoelectric compatibility-factor optimization.
- No detailed contact-resistance, thermal-interface, or temperature-dependent device-loss model.
- Fixed thermal-source and system-efficiency assumptions.

Consequently, the calculated efficiencies represent idealized computational estimates under the stated assumptions, not experimentally demonstrated device performance or validated flight-system predictions.

## Research Significance

This project provides a computational starting point for investigating thermoelectric energy-conversion technologies for space applications.

It connects temperature-dependent materials modelling with segmented thermoelectric system analysis and explores how material selection and thermal operating conditions influence potential power-generation performance.

Potential future research directions include thermoelectric compatibility optimization, temperature-dependent transport-property modelling, radiation degradation, long-duration space operation, and coupled thermal-electrical system simulations.

## Author

**Srikanth Shanmugam**

Computational Physics | Applied Physics | Space Science | Energy Systems

- GitHub: https://github.com/srikth
- Portfolio: https://srikth.github.io

---

*This repository contains a completed computational modelling and simulation project. The reported results are generated by the implemented numerical model and should be interpreted within its stated assumptions and limitations.*
