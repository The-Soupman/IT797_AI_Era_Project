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

**Starting Distance** is assumed to be a point 1m.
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
