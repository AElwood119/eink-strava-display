import unittest
import json
import tempfile
from pathlib import Path

from token_manager import load_token
from strava_api import save_activities
from json_utils import validate_json_list


class TestDataHandling(unittest.TestCase):

    def setUp(self):
        # Create temporary files for testing
        self.temp_dir = tempfile.TemporaryDirectory()
        self.token_file = Path(self.temp_dir.name) / "token.json"
        self.activity_file = Path(self.temp_dir.name) / "activities.json"

        self.required_keys = ["id", "start_date"]

        self.activity_1 = {
            "id": 1001,
            "name": "Easy Run",
            "start_date": "2026-12-21T09:00:00Z"
        }

        self.activity_2 = {
            "id": 1002,
            "name": "Long Run",
            "start_date": "2026-12-22T09:00:00Z"
        }

    def tearDown(self):
        # Remove temporary test files
        self.temp_dir.cleanup()

    def test_valid_token(self):
        token = {
            "access_token": "test_access_token",
            "refresh_token": "test_refresh_token",
            "expires_at": 2000000000
        }

        with open(self.token_file, "w") as f:
            json.dump(token, f)

        result = load_token(str(self.token_file))

        self.assertEqual(result, token)

    def test_valid_activities(self):
        activities = [self.activity_1, self.activity_2]

        with open(self.activity_file, "w") as f:
            json.dump(activities, f)

        with open(self.activity_file, "r") as f:
            loaded_activities = json.load(f)

        result = validate_json_list(
            loaded_activities,
            self.required_keys
        )

        self.assertEqual(result, activities)

    def test_empty_activities(self):
        result = validate_json_list(
            [],
            self.required_keys
        )

        self.assertEqual(result, [])

    def test_missing_activity_key(self):
        activities = [
            {"name": "Invalid Activity"}
        ]

        result = validate_json_list(
            activities,
            self.required_keys
        )

        self.assertIsNone(result)

    def test_invalid_activity_type(self):
        activities = ["Invalid Activity"]

        result = validate_json_list(
            activities,
            self.required_keys
        )

        self.assertIsNone(result)

    def test_duplicate_activities(self):
        with open(self.activity_file, "w") as f:
            json.dump([self.activity_1], f)

        incoming = [self.activity_2, self.activity_1]

        # Save the same activities twice
        save_activities(incoming, str(self.activity_file))
        save_activities(incoming, str(self.activity_file))

        with open(self.activity_file, "r") as f:
            saved = json.load(f)

        self.assertEqual(
            saved,
            [self.activity_2, self.activity_1]
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)