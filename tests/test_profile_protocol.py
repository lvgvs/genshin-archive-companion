"""Offline checks for the profile schema and disk persistence, not LLM compliance.

The small validator below only implements the schema keywords used by this
package. It is test scaffolding, not a bundled runtime/profile-management tool.
"""
from copy import deepcopy
from datetime import datetime
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = json.loads((ROOT / "resources/profile.schema.json").read_text())
EMPTY = json.loads((ROOT / "resources/profile.example.json").read_text())
STAMP = "2000-01-01T00:00:00Z"  # Synthetic fixture, not a user's confirmation.


def validate(value, rule=None):
    rule = SCHEMA if rule is None else rule
    if "$ref" in rule:
        target = SCHEMA
        for component in rule["$ref"].removeprefix("#/").split("/"):
            target = target[component]
        return validate(value, target)
    if "const" in rule and json.dumps(value) != json.dumps(rule["const"]):
        raise ValueError("wrong constant")
    if "enum" in rule and value not in rule["enum"]:
        raise ValueError("unknown enum")
    expected = rule.get("type")
    types = {"object": dict, "array": list, "string": str}
    if expected and type(value) is not types[expected]:
        raise ValueError("wrong type")
    if expected == "object":
        if not set(rule.get("required", ())).issubset(value):
            raise ValueError("missing required field")
        props = rule.get("properties", {})
        extra = rule.get("additionalProperties", True)
        for key, item in value.items():
            if "propertyNames" in rule:
                validate(key, rule["propertyNames"])
            if key in props:
                validate(item, props[key])
            elif extra is False:
                raise ValueError("unexpected field")
            elif isinstance(extra, dict):
                validate(item, extra)
    if expected == "array":
        if len(value) > rule.get("maxItems", float("inf")):
            raise ValueError("too many entries")
        if rule.get("uniqueItems"):
            serialized = [json.dumps(item, sort_keys=True) for item in value]
            if len(set(serialized)) != len(value):
                raise ValueError("duplicate entries")
        for item in value:
            validate(item, rule["items"])
    if expected == "string":
        if not rule.get("minLength", 0) <= len(value) <= rule.get("maxLength", float("inf")):
            raise ValueError("wrong string length")
        if rule.get("format") == "date-time":
            stamp = datetime.fromisoformat(value.replace("Z", "+00:00"))
            if stamp.tzinfo is None:
                raise ValueError("timestamp needs timezone")


def pref(value):
    return {"value": value, "confirmed_at": STAMP}


class ProfileTests(unittest.TestCase):
    def test_example_is_empty_and_valid(self):
        validate(EMPTY)
        self.assertEqual(EMPTY, {
            "schema_version": 1, "global_preferences": {}, "accounts": {}
        })

    def test_account_specific_preferences_validate(self):
        data = deepcopy(EMPTY)
        data["storage_consent"] = {"mode": "explicit-preferences", "confirmed_at": STAMP}
        data["global_preferences"]["language"] = pref("English")
        data["accounts"]["synthetic-account-alpha"] = {
            "preferences": {"investment_priority": pref("Comfortable rotations")}
        }
        validate(data)

    def test_unknown_version_and_boolean_version_rejected(self):
        for version in (2, True, "1"):
            data = deepcopy(EMPTY)
            data["schema_version"] = version
            with self.assertRaises(ValueError):
                validate(data)

    def test_roster_credentials_and_balance_fields_rejected(self):
        for key in ("roster", "token", "cookies", "pity", "currency"):
            data = deepcopy(EMPTY)
            data[key] = "synthetic-placeholder"
            with self.assertRaises(ValueError):
                validate(data)

    def test_unknown_preference_and_missing_timestamp_rejected(self):
        data = deepcopy(EMPTY)
        data["global_preferences"]["made_up_default"] = pref("test")
        with self.assertRaises(ValueError):
            validate(data)
        data["global_preferences"] = {"language": {"value": "English"}}
        with self.assertRaises(ValueError):
            validate(data)

    def test_invalid_date_and_unsupported_consent_rejected(self):
        for stamp in ("not-a-date", "2000-01-01T00:00:00"):
            data = deepcopy(EMPTY)
            data["global_preferences"]["language"] = {"value": "English", "confirmed_at": stamp}
            with self.assertRaises(ValueError):
                validate(data)
        data = deepcopy(EMPTY)
        data["storage_consent"] = {"mode": "all-actions-forever", "confirmed_at": STAMP}
        with self.assertRaises(ValueError):
            validate(data)

    def test_wrong_preference_type_and_duplicates_rejected(self):
        for value in ("not-a-list", ["one", "one"]):
            data = deepcopy(EMPTY)
            data["global_preferences"]["content_goals"] = pref(value)
            with self.assertRaises(ValueError):
                validate(data)

    def test_separate_process_reads_same_disk_file(self):
        # Two real Python processes, not two model/client sessions.
        with tempfile.TemporaryDirectory(prefix="companion-profile-", dir=os.environ.get("TMPDIR")) as directory:
            path = Path(directory) / "profile.json"
            data = deepcopy(EMPTY)
            data["global_preferences"]["language"] = pref("English")
            validate(data)
            writer = "import json,sys; from pathlib import Path; Path(sys.argv[1]).write_text(sys.argv[2],encoding='utf-8')"
            subprocess.run([sys.executable, "-c", writer, str(path), json.dumps(data)], check=True)
            reader = "import json,sys; from pathlib import Path; print(json.dumps(json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))))"
            result = subprocess.run([sys.executable, "-c", reader, str(path)], check=True, capture_output=True, text=True)
            actual = json.loads(result.stdout)
            validate(actual)
            self.assertEqual(data, actual)

    def test_same_field_can_differ_between_accounts(self):
        data = deepcopy(EMPTY)
        for key, value in (("synthetic-account-alpha", "Comfort"), ("synthetic-account-beta", "Challenge")):
            data["accounts"][key] = {"preferences": {"investment_priority": pref(value)}}
        validate(data)
        self.assertNotEqual(data["accounts"]["synthetic-account-alpha"], data["accounts"]["synthetic-account-beta"])

    def test_private_filename_is_gitignored(self):
        patterns = (ROOT / ".gitignore").read_text().splitlines()
        self.assertIn("profile.json", patterns)
        self.assertIn(".genshin-archive-companion/", patterns)
        if not (ROOT / ".git").exists():
            return  # Downloaded source ZIP: patterns checked, no Git index exists.
        result = subprocess.run(
            ["git", "check-ignore", "profile.json", ".genshin-archive-companion/profile.json"],
            cwd=ROOT, check=True, capture_output=True, text=True,
        )
        self.assertEqual(len(result.stdout.splitlines()), 2)

    def test_protocol_requires_read_each_conversation_and_preserves_updates(self):
        source = (ROOT / "references/persistence.md").read_text()
        for phrase in (
            "Before personalized advice in each new conversation",
            "do not treat that as approval to create it",
            "do not overwrite the durable profile",
            "preserve unrelated fields and accounts",
            "unknown schema version",
            "Read the result back",
            "Separate machines/containers do not share files automatically",
        ):
            self.assertIn(phrase, source)


if __name__ == "__main__":
    unittest.main()
