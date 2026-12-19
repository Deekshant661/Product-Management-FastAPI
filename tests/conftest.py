"""Swap the Postgres `database` module for an in-memory SQLite one BEFORE main is imported
(main creates tables and seeds at import time). App code is untouched."""
import os
import sys
import types

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

engine = create_engine("sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool)
fake_db = types.ModuleType("database")
fake_db.engine = engine
fake_db.session = sessionmaker(autocommit=False, autoflush=False, bind=engine)
sys.modules["database"] = fake_db

import database_models  # noqa: E402
import main  # noqa: E402


@pytest.fixture
def client():
    """Fresh empty tables per test."""
    from fastapi.testclient import TestClient
    database_models.Base.metadata.drop_all(engine)
    database_models.Base.metadata.create_all(engine)
    return TestClient(main.app)
