from fastapi.testclient import TestClient
from src.app import app

client = TestClient(app)


def test_github_skills_activity_exists():
    """The GitHub Skills activity should be present in the activities list."""
    response = client.get("/activities")
    assert response.status_code == 200
    activities = response.json()
    assert "GitHub Skills" in activities


def test_signup_for_github_skills():
    """Students should be able to sign up for GitHub Skills."""
    email = "test@student.edu"
    signup_resp = client.post(f"/activities/GitHub Skills/signup?email={email}")
    assert signup_resp.status_code == 200
    assert f"Signed up {email} for GitHub Skills" in signup_resp.json().get("message", "")

    # Clean up by unregistering
    unregister_resp = client.delete(f"/activities/GitHub Skills/unregister?email={email}")
    assert unregister_resp.status_code == 200
