import typing as t
from unittest.mock import MagicMock

import pytest

from pulp_glue.deb.context import PulpAptRemoteContext

HREF = "/pulp/api/v3/remotes/deb/apt/00000000-0000-0000-0000-000000000000/"


@pytest.fixture
def remote_ctx(monkeypatch: pytest.MonkeyPatch) -> PulpAptRemoteContext:
    pulp_ctx = MagicMock(fake_mode=False, api_path="/pulp/api/v3/")
    ctx = PulpAptRemoteContext(pulp_ctx)
    ctx._entity = {
        "pulp_href": HREF,
        "name": "test",
        "distributions": "noble",
        "components": "main restricted universe multiverse",
        "architectures": "amd64",
    }
    monkeypatch.setattr(ctx, "call", MagicMock(return_value={"pulp_href": HREF}))
    return ctx


def test_converge_does_not_preprocess_lists_twice(remote_ctx: PulpAptRemoteContext) -> None:
    desired: dict[str, t.Any] = {
        "distributions": ["noble", "noble-updates"],
        "components": ["main", "restricted", "universe"],
        "architectures": ["amd64", "arm64"],
    }
    changed, _, _ = remote_ctx.converge(desired)
    assert changed
    remote_ctx.call.assert_called_once()  # type: ignore[attr-defined]
    assert remote_ctx.call.call_args.kwargs["body"] == {  # type: ignore[attr-defined]
        "distributions": "noble noble-updates",
        "components": "main restricted universe",
        "architectures": "amd64 arm64",
    }
