import pandas as pd
from pathlib import Path

DATA_DIR = Path("data")
ALERTS_FILE = DATA_DIR / "alerts.csv"

def detect_bruteforce(df, threshold=3):
    alerts = []

    failed = df[df["event_type"] == "LOGIN_FAILED"]
    grouped = failed.groupby(["username", "source_ip"]).size().reset_index(name="failed_count")

    for _, row in grouped.iterrows():
        if row["failed_count"] >= threshold:
            alerts.append({
                "type": "Brute Force Suspected",
                "username": row["username"],
                "source_ip": row["source_ip"],
                "details": f"{row['failed_count']} failed logins from same IP"
            })
    return alerts

def detect_offhours(df, start=7, end=19):
    alerts = []
    logins = df[df["event_type"] == "LOGIN_SUCCESS"]

    for _, row in logins.iterrows():
        hour = row["timestamp"].hour
        if hour < start or hour >= end:
            alerts.append({
                "type": "Off Hours Login",
                "username": row["username"],
                "source_ip": row["source_ip"],
                "details": f"Login at {row['timestamp']}"
            })
    return alerts

def main():
    df = pd.read_csv(DATA_DIR / "all_logs_normalized.csv", parse_dates=["timestamp"])
    alerts = []

    alerts += detect_bruteforce(df)
    alerts += detect_offhours(df)

    alerts_df = pd.DataFrame(alerts)
    alerts_df.to_csv(ALERTS_FILE, index=False)
    print(f"[+] Detected {len(alerts)} alerts. Saved to {ALERTS_FILE}")

if __name__ == "__main__":
    main()
