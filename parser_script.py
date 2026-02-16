import re
import csv
import subprocess
import os


# Конфигурация
base_path = os.path.dirname(os.path.abspath(__file__))
log_file_path = os.path.join(base_path, 'nginx.log')
CSV_FILE = 'nginx_report.csv'
GIT_REPO_PATH = '../'  # Путь к локальному репозиторию


def parse_logs():
    regex = r'(?P<ip>\d+\.\d+\.\d+\.\d+) - - \[(?P<date>.*?)\] "(?P<request>.*?)" (?P<status>\d+) (?P<bytes>\d+)'

    data = []
    if not os.path.exists(log_file_path):
        print(f"Error: {log_file_path} not found!")

    with open(log_file_path, 'r') as f:
        for line in f:
            match = re.search(regex, line)
            if match:
                data.append(match.groupdict())


    with open(CSV_FILE, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['ip', 'date', 'request', 'status', 'bytes'])
        writer.writeheader()
        writer.writerows(data)
    print(f"Successfully converted to {CSV_FILE}")


def git_push():
    try:
        # Автоматизируем Git команды
        subprocess.run(["git", "add", CSV_FILE], check=True)
        subprocess.run(["git", "commit", "-m", "Update nginx logs report"], check=True)
        subprocess.run(["git", "push"], check=True)
        print("Pushed to Git successfully!")
    except subprocess.CalledProcessError as e:
        print(f"Git error: {e}")


if __name__ == "__main__":
    parse_logs()
    git_push() # Раскомментируй, когда настроишь Git репозиторий