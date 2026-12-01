import os
import sys
import uuid

import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from db.audit import record_event
from db.mysql import get_connection


pytestmark = pytest.mark.skipif(
    os.environ.get("RUN_MYSQL_INTEGRATION_TESTS") != "1",
    reason="MySQL integration tests are enabled in CI only.",
)


def test_record_event_is_persisted_in_mysql():
    details = f"mysql-ci-{uuid.uuid4().hex}"
    record_event("ci_mysql_test", actor_username="ci-integration-test", details=details)

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    try:
        cursor.execute(
            "SELECT event_type, actor_username, details FROM event_logs WHERE details=%s",
            (details,),
        )
        event = cursor.fetchone()

        assert event == {
            "event_type": "ci_mysql_test",
            "actor_username": "ci-integration-test",
            "details": details,
        }
    finally:
        cursor.execute("DELETE FROM event_logs WHERE details=%s", (details,))
        connection.commit()
        cursor.close()
        connection.close()
