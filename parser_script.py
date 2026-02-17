import re
import csv
import subprocess
import os


base_path = os.path.dirname(os.path.abspath(__file__))
log_file_path = os.path.join(base_path, 'nginx.log')
CSV_FILE = 'nginx_report.csv'
GIT_REPO_PATH = '../'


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
        repo_dir = os.path.dirname(os.path.abspath(__file__))

        subprocess.run(["git", "config", "user.email", "devops-bot@example.com"], cwd=repo_dir)
        subprocess.run(["git", "config", "user.name", "DevOps Bot"], cwd=repo_dir)


        subprocess.run(["git", "add", CSV_FILE], cwd=repo_dir, check=True)

        status = subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=repo_dir)
        if status.returncode != 0:
            subprocess.run(["git", "commit", "-m", "Update nginx logs report"], cwd=repo_dir, check=True)

            subprocess.run(["git", "push"], cwd=repo_dir, check=True)
            print("Pushed to Git successfully!")
        else:
            print("No changes to commit.")

    except subprocess.CalledProcessError as e:
        print(f"Git execution failed. Make sure you are authenticated in your terminal.")
        print(f"Command that failed: {' '.join(e.cmd)}")


if __name__ == "__main__":
    parse_logs()
    git_push()