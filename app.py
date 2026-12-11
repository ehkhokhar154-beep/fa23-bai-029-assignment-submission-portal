import re
from urllib.parse import urlparse
from flask import Flask, request, jsonify, render_template_string

app = Flask(__name__)
SUBMISSIONS = []

HTML_PAGE = """
<!doctype html>
<html>
<head><title>Assignment Submission Portal - FA23-BAI-029</title></head>
<body>
  <h2>Assignment Submission Portal</h2>
  <form method="post" action="/submit">
    <input type="text" name="student_name" placeholder="Student Name" /><br/>
    <input type="text" name="reg_no" placeholder="Registration Number" /><br/>
    <input type="text" name="assignment_title" placeholder="Assignment Title" /><br/>
    <input type="text" name="submission_url" placeholder="Submission URL" /><br/>
    <button type="submit">Submit</button>
  </form>
  <h3>Saved Submissions</h3>
  <ul>
    {% for s in submissions %}
      <li>{{ s.student_name }} ({{ s.reg_no }}) - {{ s.assignment_title }}: {{ s.submission_url }}</li>
    {% endfor %}
  </ul>
</body>
</html>
"""

def is_valid_url(url: str) -> bool:
    if not url or not isinstance(url, str):
        return False
    parsed = urlparse(url.strip())
    return parsed.scheme in ("http", "https") and bool(parsed.netloc) and "." in parsed.netloc

def validate_submission(data: dict):
    student_name = str(data.get("student_name", "")).strip()
    reg_no = str(data.get("reg_no", "")).strip()
    assignment_title = str(data.get("assignment_title", "")).strip()
    submission_url = str(data.get("submission_url", "")).strip()

    if not student_name:
        return False, "Student name is required."
    if not reg_no:
        return False, "Registration number is required."
    if not assignment_title:
        return False, "Assignment title is required."
    if not is_valid_url(submission_url):
        return False, "Invalid submission URL."

    return True, {
        "student_name": student_name,
        "reg_no": reg_no,
        "assignment_title": assignment_title,
        "submission_url": submission_url,
    }

@app.route("/", methods=["GET"])
def index():
    return render_template_string(HTML_PAGE, submissions=SUBMISSIONS), 200

@app.route("/submissions", methods=["GET"])
def get_submissions():
    return jsonify({"count": len(SUBMISSIONS), "submissions": SUBMISSIONS}), 200

@app.route("/submit", methods=["POST"])
def submit_assignment():
    data = request.get_json(silent=True)
    if data is None:
        data = request.form.to_dict()

    is_valid, result = validate_submission(data)
    if not is_valid:
        return jsonify({"status": "rejected", "error": result}), 400

    SUBMISSIONS.append(result)
    return jsonify({"status": "saved", "submission": result}), 201

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)