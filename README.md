# End-to-End Triage & Log Security Analyzer

## Project Overview
An automated Command Line Interface (CLI) security tool built in Python for Digital Forensics and Incident Response (DFIR). It processes security authentication logs (`auth.log`), detects potential brute-force attempts, verifies file integrity, and exports detailed triage reports.

## Features
- **File Integrity Verification:** Calculates SHA256 hash for log authentication files.
- **Log Anomaly Flagging:** Scans logs for customizable security keywords.
- **Brute Force Detection:** Identifies source IPs exceeding failed login thresholds.
- **Data Persistence:** Automatically exports findings into structured CSV reports.

## Project Structure