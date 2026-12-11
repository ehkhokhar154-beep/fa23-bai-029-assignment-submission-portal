# Assignment Submission Portal — Jenkins CI Pipeline (`FA23-BAI-029`)

Continuous Integration (CI) setup for the **Assignment Submission Portal** using **Jenkins** (Controller–Agent architecture in Docker), automated `pytest` verification, JSON test reporting, artifact archiving, and a local Flask report receiver on port `5001`.

## Project Structure

- `app.py` — Flask Assignment Submission Portal with input validation (student name, registration number, assignment title, and HTTP/HTTPS submission URL) and endpoints (`/`, `/submit`, `/submissions`).
- `receiver.py` — Local Flask report receiver running outside Docker on `0.0.0.0:5001` (`POST /report`, `GET /reports`).
- `tests/test_portal.py` — Automated `pytest` test suite covering valid submissions, missing registration numbers, and invalid submission URLs.
- `Jenkinsfile` — Declarative Jenkins pipeline executing on the `fa23-bai-029-linux` agent across all required stages (`Checkout`, `Environment Check`, `Install Dependencies`, `Test`, `Generate Report`, `Archive Artifacts`, `Send Report`) with `post { always }` reporting.
- `requirements.txt` — Python dependencies (`flask`, `pytest`, `pytest-json-report`, `requests`).

## Resource Naming Convention (`fa23-bai-029`)

| Component | Name |
| :--- | :--- |
| Jenkins Controller Container | `fa23-bai-029-jenkins-controller` |
| Jenkins Agent Container | `fa23-bai-029-jenkins-agent` |
| Jenkins Agent Node Name | `fa23-bai-029-linux` |
| Jenkins Agent Label | `fa23-bai-029-linux` |
| Jenkins Pipeline Job | `fa23-bai-029-assignment-pipeline` |
| Controller Volume | `fa23-bai-029-jenkins-home` |
| Agent Workspace Volume | `fa23-bai-029-agent-workspace` |
| Docker Network | `fa23-bai-029-jenkins-network` |

## 1. Local Setup & Running Tests

Run in PowerShell from `C:\fa23-bai-029-assignment-submission-portal`:

```powershell
pip install -r requirements.txt
$env:PYTHONPATH="."; pytest -v
