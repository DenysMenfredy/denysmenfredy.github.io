import unittest

from memory_profile import (
    connect,
    delete_preference,
    get_preference,
    update_preference,
)


class ProfileMemoryTests(unittest.TestCase):
    def setUp(self):
        self.db = connect(":memory:")
        self.scope = {
            "owner_id": "customer-a",
            "namespace": "support",
            "key": "digest",
        }
        update_preference(
            self.db,
            **self.scope,
            value="weekly-email",
            source_ref="event-1",
        )

    def tearDown(self):
        self.db.close()

    def test_changed_preference_supersedes_old_value(self):
        update_preference(
            self.db,
            **self.scope,
            value="in-app",
            source_ref="event-2",
        )
        result = get_preference(self.db, **self.scope)
        self.assertEqual(result["value"], "in-app")
        self.assertEqual(result["source_ref"], "event-2")
        self.assertEqual(
            self.db.execute(
                "SELECT COUNT(*) FROM memories WHERE superseded_at IS NOT NULL"
            ).fetchone()[0],
            1,
        )

    def test_different_owner_cannot_retrieve_record(self):
        scope = {**self.scope, "owner_id": "customer-b"}
        self.assertIsNone(get_preference(self.db, **scope))

    def test_different_namespace_cannot_retrieve_record(self):
        scope = {**self.scope, "namespace": "other"}
        self.assertIsNone(get_preference(self.db, **scope))

    def test_expired_record_is_not_returned(self):
        self.db.execute(
            "UPDATE memories SET expires_at = ? WHERE owner_id = ?",
            ("2000-01-01T00:00:00+00:00", self.scope["owner_id"]),
        )
        self.assertIsNone(get_preference(self.db, **self.scope))

    def test_deleted_record_is_not_returned(self):
        delete_preference(self.db, **self.scope)
        self.assertIsNone(get_preference(self.db, **self.scope))
        self.assertEqual(
            self.db.execute("SELECT COUNT(*) FROM memories").fetchone()[0],
            0,
        )

    def test_missing_memory_returns_empty_result(self):
        scope = {**self.scope, "key": "unknown"}
        self.assertIsNone(get_preference(self.db, **scope))


if __name__ == "__main__":
    unittest.main()
