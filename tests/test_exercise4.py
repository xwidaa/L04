import os
import sqlite3
import subprocess

import pytest

import exercise4
from exercise4 import *


# bug report 1
def test_r1_admin_password_hardcoded():
    import inspect
    assert "admin123" not in inspect.getsource(exercise4)


# bug report 2
def test_r2_password_comparison():
    import inspect
    assert "compare_digest" in inspect.getsource(check_admin)


# bug report 3
def test_r3_sql_injection_vulnerability():
    import sqlite3
    import os

    # Create an in-memory SQLite database
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE users (username TEXT);")
    db.execute("INSERT INTO users (username) VALUES ('alice');")
    db.commit()

    # Test with a malicious username that would cause SQL injection if not properly handled
    malicious_username = "admin' OR '1'='1"
    result = find_user(db, malicious_username)

    # The function should return None because the query is parameterized and safe
    assert result is None
