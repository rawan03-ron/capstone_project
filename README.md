# 🔍 End-to-End Triage & Log Security Analyzer

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Domain](https://img.shields.io/badge/Domain-DFIR_&_SOC_Triage-6A0DAD?style=for-the-badge)
![MITRE ATT&CK](https://img.shields.io/badge/MITRE_ATT&CK-T1110_Brute_Force-B91C1C?style=for-the-badge)
![Compliance](https://img.shields.io/badge/GRC_Control-ISO_27001_A.8.15-1E3A8A?style=for-the-badge)

**Author:** Rawan Nassef Samreen  
**Category:** Digital Forensics & Incident Response (DFIR) / Automated Threat Triage  

---

## 1. Project Overview

An automated Command Line Interface (CLI) security tool built in **Python** for **Digital Forensics and Incident Response (DFIR)** and **SOC Tier-1/Tier-2 triage**. The tool ingests Linux authentication logs (`auth.log`), verifies forensic evidence integrity using cryptographic `SHA-256` hashing, scans for high-risk security keywords, detects brute-force attack patterns (`MITRE ATT&CK T1110`), and generates structured CSV audit reports (`triage_report.csv`) for incident documentation and compliance review.

---

## 2. Core Features

* **🔐 Forensic Evidence Integrity (`SHA-256`):** Computes and logs the `SHA-256` cryptographic hash of target log files prior to parsing to maintain chain-of-custody standards.
* **🔎 Anomaly & Keyword Flagging:** Scans log entries against high-risk security indicators (`CRITICAL`, `Unauthorized`) to surface immediate security alerts.
* **🚨 Automated Brute-Force Detection (`T1110`):** Parses authentication records to identify source IP addresses exceeding configurable failed login thresholds (`Threshold > 2`).
* **📊 Structured CSV Reporting:** Automatically exports triaged findings, offending IP metrics, and integrity hashes into `data/triage_report.csv` for SIEM ingestion or GRC audit trails.

---

## 3. Repository Structure

```text
capstone_project/
├── data/
│   ├── auth.log                    # Sample Linux authentication log file
│   └── triage_report.csv           # Generated forensic triage summary report
├── images/
│   ├── 01-cli-triage-execution.png # Live CLI execution & hash verification output
│   └── 02-csv-triage-report.png    # Structured CSV audit report output
├── src/
│   ├── __init__.py                 # Package initializer
│   ├── main.py                     # CLI entry point & execution workflow
│   ├── logic.py                    # Core brute-force & keyword detection engine
│   └── utils.py                    # SHA-256 hashing & CSV export utilities
├── requirements.txt                # Python dependencies (pandas, requests)
├── .gitignore                      # Git exclusion rules
└── README.md                       # Project documentation
```

---

## 4. Installation & Usage

### Prerequisites
* Python 3.8 or higher (`pandas`, `requests`)

### Quick Start
1. **Clone the repository:**
   ```bash
   git clone [https://github.com/rawan03-ron/capstone_project.git](https://github.com/rawan03-ron/capstone_project.git)
   cd capstone_project
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the triage analyzer:**
   ```bash
   python src/main.py
   ```
   *(On Windows environments using the Python Launcher, run `py src/main.py`)*

---

## 5. Execution & Evidence Gallery

### Live CLI Execution & Integrity Verification
![CLI Triage Execution](images/01-cli-triage-execution.png)

### Exported Forensic CSV Triage Report
![CSV Triage Report](images/02-csv-triage-report.png)

---

## 6. Security & GRC Control Alignment

This tool directly supports technical security controls across major governance frameworks:
* **ISO/IEC 27001:2022 (Control A.8.15 — Logging & A.8.16 — Monitoring Activities):** Automates log review, anomaly detection, and tamper-evident log integrity verification.
* **NIST SP 800-61 (Incident Handling Guide):** Accelerates the **Detection & Analysis** phase by triaging raw authentication telemetry into actionable indicators of compromise (IoCs
