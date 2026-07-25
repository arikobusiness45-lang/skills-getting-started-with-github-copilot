import copy
import uuid

from fastapi.testclient import TestClient

from src.app import app, activities


client = TestClient(app)


def test_duplicate_signup_returns_error_and_does_not_duplicate_participant():
    original_activities = copy.deepcopy(activities)

    try:
        email = f"{uuid.uuid4().hex}@example.com"
        activity_name = "Chess Club"

        first_response = client.post(
            f"/activities/{activity_name}/signup?email={email}",
        )
        assert first_response.status_code == 200

        second_response = client.post(
            f"/activities/{activity_name}/signup?email={email}",
        )

        assert second_response.status_code == 400
        assert second_response.json()["detail"] == "Student already signed up for this activity"
        assert activities[activity_name]["participants"].count(email) == 1
    finally:
        activities.clear()
        activities.update(copy.deepcopy(original_activities))
