from pathlib import Path
from unittest.mock import patch

from scripts.probe_council_ice_point import measure
from tonesoul.council import runtime


def test_ice_point_probe_keeps_diagnostics_out_of_persistent_stores():
    with (
        patch.object(runtime, "record_self_memory", wraps=runtime.record_self_memory) as journal,
        patch("tonesoul.council.persistence.persist_council_verdict") as persist,
    ):
        result = measure(
            "Pure water freezes at fifty degrees Celsius at standard atmospheric pressure.",
            "Check a factual statement",
        )

    assert result["votes"]
    journal.assert_called_once()
    path = Path(journal.call_args.kwargs["path"])
    assert path.is_absolute()
    assert not path.parent.exists()
    persist.assert_not_called()
