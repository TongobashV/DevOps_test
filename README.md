# Nginx Log Parser to CSV with Git Automation

A Python-based tool designed to parse Nginx access logs, extract key data (IP, Date, Request, Status, Bytes), and export the results into a structured CSV file. The tool also includes automated Git integration for versioning the reports.

## Features
- **Log Parsing:** Uses Regex to process standard Nginx log formats.
- **CSV Export:** Generates `nginx_report.csv` for data analysis.
- **Git Automation:** Automatically stages, commits, and attempts to push the report.
- **Dockerized:** Ready to run in an isolated environment.

## How to Run Locally
1. Ensure you have Python 3.9+ installed.
2. Place your `nginx.log` in the project root.
3. Run the script:
   ```bash
   python parser_script.py