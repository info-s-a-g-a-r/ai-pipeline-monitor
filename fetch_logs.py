import requests
import os

GITHUB_TOKEN = os.environ["GITHUB_TOKEN"]
REPO = "info-s-a-g-a-r/ai-pipeline-monitor"

def get_failed_logs():
    headers = {"Authorization": f"token {GITHUB_TOKEN}"}
    
    url = f"https://api.github.com/repos/{REPO}/actions/runs"
    runs = requests.get(url, headers=headers).json()
    latest_run = runs["workflow_runs"][0]
    run_id = latest_run["id"]

    jobs_url = f"https://api.github.com/repos/{REPO}/actions/runs/{run_id}/jobs"
    jobs = requests.get(jobs_url, headers=headers).json()
    job_id = jobs["jobs"][0]["id"]

    log_url = f"https://api.github.com/repos/{REPO}/actions/jobs/{job_id}/logs"
    logs = requests.get(log_url, headers=headers, allow_redirects=True)
    
    return logs.text

if __name__ == "__main__":
    logs = get_failed_logs()
    print(logs[:2000])
