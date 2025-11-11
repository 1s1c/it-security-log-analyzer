# IT Security Log Analyzer

This project simulates a lightweight Security Operations / IT monitoring tool.

It ingests sample Windows, VPN, and web server logs, then:
- Detects suspicious login behavior (brute force attempts, logins from new countries/IPs)
- Flags access outside normal hours
- Identifies repeated failed VPN or admin login attempts
- Generates a simple incident summary report

## Why this project?

As an IT student focused on infrastructure and security, this shows:
- Comfort with log analysis
- Basic security monitoring concepts (failed logins, geolocation anomalies)
- Python scripting and automation
- Thinking aligned with SOC / security analyst workflows

## Features

- Centralized log parsing from multiple sources
- Rule-based alerts (easy to extend)
- Summary of:
  - Top suspicious IPs
  - At-risk accounts
  - Failed vs successful login ratios
- Generates a Markdown security report

## Tech Stack

- Python 3
- pandas

## How to Run

```bash
git clone https://github.com/<your-username>/it-security-log-analyzer.git
cd it-security-log-analyzer

pip install -r requirements.txt
python src/parse_logs.py
python src/detect_alerts.py
python src/report_generator.py
