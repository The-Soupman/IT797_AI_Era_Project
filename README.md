# Marymount University — IT797: The AI Era
### Team Shannon — Fall 2026 Class Project Repository

---

## 📖 Overview

This repository houses the collaborative work and deliverables of **Team Shannon** for **IT797: The AI Era** at **Marymount University** during the **Fall 2026** semester. 

The project explores advanced artificial intelligence paradigms, practical implementations, and emerging challenges across the evolving AI landscape.

---

## 🎯 Problem Description

Design a system that transmits information reliably over a noisy channel (e.g., a simulation of electromagnetic interference or signal loss).

---

## 🤖 AI Solution Focus

**Error Correction and Robustness:** The AI must learn optimal encoding/decoding strategies to minimize the Bit Error Rate (BER).

---

## 👥 Team Shannon Members

| Name | Role / Contributions | GitHub / Contact | Email
| :--- | :--- | :--- | :---
| **Ryan Campbell** | Team Member | [@The-Soupman](https://github.com/The-Soupman/) | [rmc88514@marymount.edu](mailto:rmc88514@marymount.edu)
| **Mazin Abbas** | Team Member | [@MazinAbbas](https://github.com) | [mabbas@marymount.edu](mailto:mabbas@marymount.edu)
| **Jamison Chochrek** | Team Member | [@JamisonChochrek](https://github.com) |[jchochre@marymount.edu](mailto:jchochre@marymount.edu)
| **John Dowbachuk** | Team Member | [@Jdowbachuk01](https://github.com/Jdowbachuk01/) |[jdowbach@marymount.edu](mailto:jdowbach@marymount.edu)
| **Meysam Tahmasebi** | Team Member | [@sirmeysam](https://github.com/sirmeysam/) |[m0t82812@marymount.edu](mailto:m0t82812@marymount.edu)
| **Dathan Knott** | Team Member | [@CyberKnott](https://github.com/CyberKnott/) |[d0k98102@marymount.edu](mailto:d0k98102@marymount.edu)

---

## 📁 Repository Structure

```text
├── docs/               # Project documentation, proposal, and research notes
├── src/                # Core source code, pipelines, and application logic
├── notebooks/          # Exploratory data analysis (EDA) and experimental notebooks
├── data/               # Datasets, benchmarks, and sample inputs (or download scripts)
├── tests/              # Unit tests, integration tests, and validation scripts
├── .gitignore          # Ignored files and build artifacts
└── README.md           # Project overview and instructions
```

---

## 🚀 Getting Started

### Prerequisites
- Python 3.13.5+ (or project-specified runtime)
- Git

### Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/<organization-or-user>/it797-team-shannon.git
   cd it797-team-shannon
   ```

2. **Set up a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

### Using the script
The script provide many default setting for a quick run through (and test) of the system. All values use the metric system.

**Starting Distance** is assumed to be a point 1m from the source. This is not configuratble.


| Parameter | Description | Default Setting |
| :--- | :--- | :--- 
| **Minimum Distance** | is the minimum distance to begin calculations. | Default is 50m.
| **Maximum Distance** | is maximum distance to calculate values for. | Default is 800m.
| **Step Distance** | simulates reading a specific intervals between minimum and maximum.
| **Frequency** WiFi | frequencies of 2.4 or 5GHz is accepted. | Default is 2.4GHz.
| **Transmit Power** | simulates the power used to transmit the signal. | Default is 12 dBm.
| **Noise Floor** | is the amount of noise present in a channel with no signal present. | Default is -90 dBm.
| **Bandwidth** | is the theoretical range of frequencies that can be transmitted (Shannon-Hartley). | Default is 20e6.
| **Path Loss Exponent** | indicates how impactful obstacles, such as walls, concrete, etc., are in degrading the signal. | Default is 3.2.

Changing different parameters will impact the results. For example:

````
*******  Using simply the default parameters: *******

[CONFIG MODULE] Setting up simulation parameters...
[CONFIG MODULE] Current Freq: 2.4 GHz

[CONFIG MODULE] Enter WiFi band: ('2.4' or '5', or press Enter to keep the default):
Enter transmit power in dBm [0 - 30] (Default 12.0):
Enter noise floor in dBm [-100 to -60] (Default: -90.0):
Enter path loss exponent / obstacles [2.0 to 4.0] (Default 3.2):
[CONFIG] Simulator configuration updated with valid parameters...

[RUNNER] Starting simulation sweep from 50.0m to 800.0m...

=========================================================================================================
                 SIMULATION RESULTS SUMMARY RESULTS
=========================================================================================================
Dist(m)  | SNR(dB)  | Cap(Mbps)  | Derived BER  | Bit Err | Status   | Payload
---------------------------------------------------------------------------------------------------------
50.0     | 7.6      | 55.04      | 0.00035      | 1        | FAIL     | I've seen things you people wouldn't believe. Attack ships on fire off the shoulder of Orion. I watched C-beams glitter in the dark near the Tannhäuser Gate. All those moeents will be lost in time, like tears in rain. Time to die.
100.0    | -2.0     | 14.00      | 0.13191      | 760      | FAIL     |
                                                                        /ve�o�%o pHx.gs YOM P%gple$v-w�En'6!b5l9~e� AtPq+k"�h�@g*O� fi`h �ft 4m sKouldg�"nvpE2n H s!|rhe�K�Bqqms0flktteq y~ v(da6i"n%ap`|HdDTa�nh��}r%rbGaTd>a@}�rhos5!onm$�pS��mnm$fD$loqy �@t�oe)�h k� TEaRS0i�"�i�. Tim% �o@dne.
...
...
=========================================================================================================

[CSV EXPORTER] Writing results to 'shannon_sim_results.csv'...
[CSV EXPORTER] Successfully exporter 16 rows to shannon_sim_results.csv



******* Modifying the Transmit Power and PAth Loss Exponent *******

[CONFIG MODULE] Setting up simulation parameters...
[CONFIG MODULE] Current Freq: 2.4 GHz

[CONFIG MODULE] Enter WiFi band: ('2.4' or '5', or press Enter to keep the default):
Enter transmit power in dBm [0 - 30] (Default 12.0): 30
Enter noise floor in dBm [-100 to -60] (Default: -90.0):
Enter path loss exponent / obstacles [2.0 to 4.0] (Default 3.2): 2.75
[CONFIG] Simulator configuration updated with valid parameters...

[RUNNER] Starting simulation sweep from 50.0m to 800.0m...

=========================================================================================================
                 SIMULATION RESULTS SUMMARY RESULTS
=========================================================================================================
Dist(m)  | SNR(dB)  | Cap(Mbps)  | Derived BER  | Bit Err | Status   | Payload
---------------------------------------------------------------------------------------------------------
50.0     | 33.2     | 220.80     | 0.00000      | 0        | PASS     | I've seen things you people wouldn't believe. Attack ships on fire off the shoulder of Orion. I watched C-beams glitter in the dark near the Tannhäuser Gate. All those moments will be lost in time, like tears in rain. Time to die.
100.0    | 25.0     | 165.88     | 0.00000      | 0        | PASS     | I've seen things you people wouldn't believe. Attack ships on fire off the shoulder of Orion. I watched C-beams glitter in the dark near the Tannhäuser Gate. All those moments will be lost in time, like tears in rain. Time to die.
150.0    | 20.1     | 133.90     | 0.00000      | 0        | PASS     | I've seen things you people wouldn't believe. Attack ships on fire off the shoulder of Orion. I watched C-beams glitter in the dark near the Tannhäuser Gate. All those moments will be lost in time, like tears in rain. Time to die.
200.0    | 16.7     | 111.40     | 0.00000      | 0        | PASS     | I've seen things you people wouldn't believe. Attack ships on fire off the shoulder of Orion. I watched C-beams glitter in the dark near the Tannhäuser Gate. All those moments will be lost in time, like tears in rain. Time to die.
...
...
...
450.0    | 7.0      | 51.70      | 0.00078      | 456      | FAIL     | I've seen things you people wouldn't believe. Attack ships on fire off the sho�lder of Orion. I watched C-beams glitter in the dark near the TannhäuserGate. All those moments will be lost in time, like tears in rain. Time to die.
500.0    | 5.7      | 44.92      | 0.00311      | 8        | FAIL     | I've seen things you people woumdn't believe. Attack ships of fire off the shoulder of Orimn. I watched C-beams glitter in txe dark near0the Tannhäuser Gate. ALl dhose moments will be lost!in time, like tears in rain. Time to die.
550.0    | 4.6      | 39.12      | 0.00820      | 12       | FAIL     | I've seen things you people wouldn't believe. Attack ships on fire"off the rhoulder of Orion> I watched C-beams glitte2 in the dark near dhe Tannhäuser GaTe. All those`mkments will be lost cn time, like taars in rain. Time to `ie.
...
...
...
=========================================================================================================

[CSV EXPORTER] Writing results to 'shannon_sim_results.csv'...
[CSV EXPORTER] Successfully exporter 16 rows to shannon_sim_results.csv

````
### Output
The script sends output directly to the screen AND to a CSV file on the system, "````shannon_sim_results.csv````". This file will capture the raw data for analysis, if desired: it will overwrite itself on each iteration.


### Notes
Several tests have been run that seem to show all PASS or all FAIL. It is recommended to change the parameters to get a good mix from the simulation.
Two modules were added to provide additional capability and present advancements on Shannon's original work:

#### Log Distance Path Loss
Predicts a reduction in the signal strength as decreases with distance changes. Useful in indoor environments, with the premise of a drone in a stadium for example. For more information, see [Log-distance path loss model](https://en.wikipedia.org/wiki/Log-distance_path_loss_model).

#### SNR-to-BER
Computes the received signal strenght, Signal-to-Noise (SNR), and maps SNR ro a Bit Error Rate (BER) using BPSK/QPSK approximations.

#### Shannon Capacity Calculation
Computes the maximum theoretical channel capacity using the Shannon-Hartley Theorem: C= B * log2(1 + SNR)

#### MatPlot
The file ````'plot_simulation_results.py'````, can be executed to produce a graph based on the ````shannon_sim_results.csv````.

![screenshot of graph]<img width="771" height="712" alt="image" src="https://github.com/user-attachments/assets/e3aa5166-c05e-426c-8a4d-4079da437236" />

---

## 📅 Milestones & Deliverables

- [x] Project Initiation & Team Formation (Team Shannon)
- [x] Topic Proposal & Problem Formulation
- [ ] Literature Review & Baseline Implementation
- [x] Core Model / System Development
- [ ] Evaluation, Benchmarking & Testing
- [ ] Final Presentation & Project Report

---

## 📄 License & Academic Integrity

This project is created for educational and research purposes as part of the graduate curriculum at Marymount University. All contributors adhere to the Marymount University Academic Integrity Code.
