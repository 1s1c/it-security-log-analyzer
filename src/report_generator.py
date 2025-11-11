import pandas as pd
from pathlib import Path
from datetime import datetime

DATA_DIR = Path("data")
REPORTS_DIR = Path("reports")
REPORTS_DIR.mkdir(exist_ok=True)

def main():
    logs = pd.read_csv(DATA_DIR / "all_logs_normalized.csv", parse_dates=["timestamp"])
    alerts = pd.read_csv(DATA_DIR / "alerts.csv") if (DATA_DIR / "alerts.csv").exists() else pd.DataFrame()

    total_logins = (logs["event_type"] == "LOGIN_SUCCESS").sum()
    failed_logins = (logs["event_type"] == "LOGIN_FAILED").sum()

    report_path = REPORTS_DIR / "sample_security_report.md"
    with open(report_path, "w") as f:
        f.write(f"# Security Log Analysis Report\n")
        f.write(f"Generated: {datetime.now()}\n\n")
        f.write(f"## Summary\n")
        f.write(f"- Total events: {len(logs)}\n")
        f.write(f"- Successful logins: {total_logins}\n")
        f.write(f"- Failed logins: {failed_logins}\n")
        if total_logins + failed_logins > 0:
            fail_rate = failed_logins / (total_logins + failed_logins) * 100
            f.write(f"- Failed login rate: {fail_rate:.1f}%\n\n")

        if not alerts.empty:
            f.write("## Alerts\n")
            for _, row in alerts.iterrows():
                f.write(f"- **{row['type']}** | {row['username']} | {row['source_ip']} | {row['details']}\n")
        else:
            f.write("## Alerts\n- No alerts detected.\n")

    print(f"[+] Report generated at {report_path}")

if __name__ == "__main__":
    main()
