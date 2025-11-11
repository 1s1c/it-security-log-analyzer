import pandas as pd
from pathlib import Path

DATA_DIR = Path("data")

def load_logs():
    windows = pd.read_csv(DATA_DIR / "windows_logs_sample.csv", parse_dates=["timestamp"])
    windows["source"] = "windows"

    # if you add more logs, load and concat here

    all_logs = windows.sort_values("timestamp")
    all_logs.to_csv(DATA_DIR / "all_logs_normalized.csv", index=False)
    print("[+] Combined logs saved to data/all_logs_normalized.csv")

if __name__ == "__main__":
    load_logs()
