"""Fixtures for browser end-to-end tests."""

import threading
from collections.abc import Iterator
from pathlib import Path

import pytest
from werkzeug.serving import make_server

from app import create_app


@pytest.fixture(scope="session")
def base_url() -> str | None:
    """Use absolute URLs supplied by the live_server fixture."""
    return None


@pytest.fixture
def live_server(tmp_path: Path) -> Iterator[str]:
    app = create_app(str(tmp_path / "e2e.db"))
    server = make_server("127.0.0.1", 0, app)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield f"http://127.0.0.1:{server.server_port}"
    finally:
        server.shutdown()
        thread.join(timeout=2)
