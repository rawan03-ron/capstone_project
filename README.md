# 🔍 End-to-End Triage & Log Security Analyzer

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Domain](https://img.shields.io/badge/Domain-DFIR_&_SOC_Triage-6A0DAD?style=for-the-badge)
![MITRE ATT&CK](https://img.shields.io/badge/MITRE_ATT&CK-T1110_Brute_Force-B91C1C?style=for-the-badge)
![Compliance](https://img.shields.io/badge/GRC_Control-ISO_27001_A.8.15-1E3A8A?style=for-the-badge)

**Author:** Rawan Nassef Samreen  
**Category:** Digital Forensics & Incident Response (DFIR) / Automated Threat Triage  

---

## 1. Project Overview

An automated Command Line Interface (CLI) security tool built in **Python** for **Digital Forensics and Incident Response (DFIR)** and **SOC Tier-1/Tier-2 triage**. The tool ingests Linux authentication logs (`auth.log`), verifies forensic evidence integrity using cryptographic hashing, detects brute-force attack patterns (`MITRE ATT&CK T1110`), flags anomalous security events, and generates structured CSV audit reports for incident documentation and compliance review.

---

## 2. Core Features

* **🔐 Forensic Evidence Integrity (`SHA-256`):** Computes and logs the `SHA-256` cryptographic hash of target log files prior to parsing to maintain chain-of-custody standards.
* **🚨 Automated Brute-Force Detection (`T1110`):** Parses authentication records to identify source IP addresses exceeding configurable failed login thresholds.
* **🔎 Anomaly & Keyword Flagging:** Scans log entries against customizable high-risk security indicators (e.g., `Failed password`, `Invalid user`, `sudo`, `session opened`).
* **📊 Structured CSV Reporting:** Automatically exports triaged findings, offending IP metrics, and timestamps into clean CSV reports for SIEM ingestion or GRC audit trails.

---

## 3. Repository Structure

```text
capstone_project/
├── data/                   # Sample authentication logs (auth.log) & exported CSV triage reports
├── src/                    # Core Python CLI source code modules (hashing, log parser, reporter)
├── requirements.txt        # Python dependencies
├── .gitignore              # Git exclusion rules
└── README.md               # Project documentation
```

---

## 4. Installation & Usage

### Prerequisites
* Python 3.8 or higher
* Linux / Windows terminal environment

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
   *(Note: Check `src/` for the main entry script filename if named differently, such as `analyzer.py` or `triage.py`).*

---

## 5. Sample Triage Output

```text
============================================================
   END-TO-END DFIR TRIAGE & LOG SECURITY ANALYZER
============================================================
[+] Target Log File : data/auth.log
[+] SHA-256 Hash    : e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
[+] Status          : Integrity Verified

[!] Brute-Force Alert (MITRE T1110):
    -> Source IP: 192.168.1.105 | Failed Attempts: 18 (Threshold Exceeded)
    -> Source IP: 10.0.2.44     | Failed Attempts: 12 (Threshold Exceeded)

[+] Exported Triage Report -> data/triage_report.csv
============================================================
```

---

## 6. Security & GRC Control Alignment

This tool directly supports technical security controls across major governance frameworks:
* **ISO/IEC 27001:2022 (Control A.8.15 — Logging & A.8.16 — Monitoring Activities):** Automates log review, anomaly detection, and tamper-evident log integrity verification.
* **NIST SP 800-61 (Incident Handling Guide):** Accelerates the **Detection & Analysis** phase by triaging raw authentication telemetry into actionable indicators of compromise (IoCs).
