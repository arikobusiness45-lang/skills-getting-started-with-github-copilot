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


def test_unregister_participant_removes_email_from_activity():
    original_activities = copy.deepcopy(activities)

    try:
        email = f"{uuid.uuid4().hex}@example.com"
        activity_name = "Chess Club"

        signup_response = client.post(
            f"/activities/{activity_name}/signup?email={email}",
        )
        assert signup_response.status_code == 200

        unregister_response = client.delete(
            f"/activities/{activity_name}/unregister?email={email}",
        )

        assert unregister_response.status_code == 200
        assert unregister_response.json()["message"] == f"Unregistered {email} from {activity_name}"
        assert email not in activities[activity_name]["participants"]
    finally:
        activities.clear()
        activities.update(copy.deepcopy(original_activities))
