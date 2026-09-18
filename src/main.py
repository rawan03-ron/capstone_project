import sys
import os

# إضافة مجلد المشروع الرئيسي إلى المسار للتعرف على الحزم
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.logic import SecurityTriageAnalyzer
from src.utils import calculate_sha256

def run_cli():
    print("==================================================")
    print("   End-to-End DFIR Triage & Security Analyzer     ")
    print("==================================================")

    log_path = os.path.join("data", "auth.log")
    analyzer = SecurityTriageAnalyzer(log_path)

    # 1. File Integrity Verification
    file_hash = calculate_sha256(log_path)
    print(f"\n[1] Log File SHA256 Integrity: {file_hash}")

    # 2. Keyword Matching Analysis
    keywords = ["CRITICAL", "Unauthorized"]
    print(f"\n[2] Scanning for Keywords {keywords}:")
    matched_logs = analyzer.flag_keywords(keywords)
    for log in matched_logs:
        print(f"    -> {log}")

    # 3. IP Threshold Flagging (Brute Force Detection)
    print("\n[3] Checking for Brute Force Attempts (Threshold > 2):")
    flagged_ips = analyzer.detect_brute_force_ips(threshold=2)
    for ip, count in flagged_ips.items():
        print(f"    [!] FLAGGED IP: {ip} with {count} failed attempts")

    # 4. Data Persistence (CSV Report)
    output_report = os.path.join("data", "triage_report.csv")
    print("\n[4] Exporting Triage Summary Report...")
    analyzer.export_summary_csv(output_report, flagged_ips)

    print("\n[✔] Capstone Execution Finished Successfully!")

if __name__ == "__main__":
    run_cli()