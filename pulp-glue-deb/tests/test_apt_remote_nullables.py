from unittest.mock import MagicMock

import pytest

from pulp_glue.deb.context import PulpAptRemoteContext


@pytest.mark.parametrize("field", ["ca_cert", "client_cert", "client_key", "proxy_url"])
def test_empty_string_translates_to_null(field: str) -> None:
    remote_ctx = PulpAptRemoteContext(MagicMock())
    assert remote_ctx.preprocess_entity({field: ""}) == {field: None}
