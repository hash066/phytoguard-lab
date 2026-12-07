import pytest

from src.transport import hysplit


def test_hysplit_stub():
    with pytest.raises(RuntimeError, match="HYSPLIT_NOT_AVAILABLE"):
        hysplit.run()
