import pytest
from app import app, SUBMISSIONS

@pytest.fixture(autouse=True)
def clear_submissions():
    SUBMISSIONS.clear()
    yield
    SUBMISSIONS.clear()

@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as test_client:
        yield test_client

def test_valid_submission_saved_and_displayed(client):
    payload = {
        "student_name": "Ehsan Ul Haq",
        "reg_no": "FA23-BAI-029",
        "assignment_title": "Jenkins CI Lab",
        "submission_url": "https://github.com/ehkhokhar154-beep/fa23-bai-029-assignment-submission-portal",
    }
    res = client.post("/submit", json=payload)
    assert res.status_code == 201
    assert res.get_json()["status"] == "saved"
    assert len(SUBMISSIONS) == 1

    page_res = client.get("/")
    assert page_res.status_code == 200
    assert b"FA23-BAI-029" in page_res.data
    assert b"Jenkins CI Lab" in page_res.data

def test_missing_reg_no_rejected(client):
    payload = {
        "student_name": "Ehsan Ul Haq",
        "reg_no": "",
        "assignment_title": "Jenkins CI Lab",
        "submission_url": "https://github.com/ehkhokhar154-beep/fa23-bai-029-assignment-submission-portal",
    }
    res = client.post("/submit", json=payload)
    assert res.status_code == 400
    assert res.get_json()["status"] == "rejected"
    assert len(SUBMISSIONS) == 0

def test_invalid_submission_url_rejected(client):
    payload = {
        "student_name": "Ehsan Ul Haq",
        "reg_no": "FA23-BAI-029",
        "assignment_title": "Jenkins CI Lab",
        "submission_url": "invalid-url-without-scheme",
    }
    res = client.post("/submit", json=payload)
    assert res.status_code == 400
    assert res.get_json()["status"] == "rejected"
    assert len(SUBMISSIONS) == 0