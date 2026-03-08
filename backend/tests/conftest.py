import os
import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

BACKEND_DIR = Path(__file__).resolve().parents[1]
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))


@pytest.fixture()
def client(tmp_path: Path) -> TestClient:
    db_path = tmp_path / "test.db"
    os.environ["IM_DATABASE_URL"] = f"sqlite:///{db_path.as_posix()}"
    os.environ.pop("IM_GROQ_API_KEY", None)

    import app.db as db
    import app.models as models
    import app.main as main

    db.Base.metadata.create_all(bind=db.engine)
    return TestClient(main.app)

