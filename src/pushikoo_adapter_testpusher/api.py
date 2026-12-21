"""Local delivery sink: one JSON line per successful push, no remote recipients."""

import json
from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class FileReceipt:
    id: str
    mime: str
    size: int
    sha256: str


def deliver(
    *,
    sender: str,
    to_userid: str,
    call_id: str,
    source_id: str,
    markdown: str,
    files: list[FileReceipt],
) -> None:
    # Never serialize ctx, account objects, file URLs or binary content into the log.
    record = {
        "event": "testpush",
        "call_id": call_id,
        "source_id": source_id,
        "sender": sender,
        "to_userid": to_userid,
        "markdown": markdown,
        "files": [asdict(file) for file in files],
    }
    print(json.dumps(record, ensure_ascii=False), flush=True)
