import re
import csv
from collections import Counter
from src.utils import file_exists, calculate_sha256

class SecurityTriageAnalyzer:
    """OOP Class to handle DFIR Triage and Log Anomaly Detection."""

    def __init__(self, log_filepath: str):
        self.log_filepath = log_filepath

    def flag_keywords(self, keywords: list) -> list:
        """Scan log file for critical keywords."""
        matched_lines = []
        if not file_exists(self.log_filepath):
            print(f"[!] Error: File '{self.log_filepath}' not found.")
            return matched_lines

        with open(self.log_filepath, "r", encoding="utf-8") as f:
            for line in f:
                if any(keyword in line for keyword in keywords):
                    matched_lines.append(line.strip())
        return matched_lines

    def detect_brute_force_ips(self, threshold: int = 2) -> dict:
        """Identify source IPs exceeding failed password threshold."""
        ip_counts = Counter()
        if not file_exists(self.log_filepath):
            return {}

        with open(self.log_filepath, "r", encoding="utf-8") as f:
            for line in f:
                if "Failed password" in line:
                    match = re.search(r"\d+\.\d+\.\d+\.\d+", line)
                    if match:
                        ip_counts[match.group()] += 1

        return {ip: count for ip, count in ip_counts.items() if count > threshold}

    def export_summary_csv(self, output_filepath: str, flagged_ips: dict):
        """Persist triage results to a CSV file."""
        with open(output_filepath, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["Suspicious_IP", "Failed_Attempts", "Hash_Integrity"])
            file_hash = calculate_sha256(self.log_filepath)
            
            for ip, count in flagged_ips.items():
                writer.writerow([ip, count, file_hash])
        print(f"[+] Triage summary exported successfully to: {output_filepath}")