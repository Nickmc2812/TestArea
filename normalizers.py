"""Turn raw Zendesk tickets and Slack messages into BugReport objects."""
import re
from datetime import datetime, timezone

from .models import BugReport

COMPONENT_KEYWORDS = {
    "completion": ["tab completion", "completion", "autocomplete"],
    "chat": ["chat", "conversation", "history"],
    "agent": ["agent", "applied", "monorepo"],
    "indexing": ["index", "indexing"],
    "terminal": ["terminal", "powershell", "ansi"],
    "startup": ["launch", "startup", "extension host"],
    "diff-ui": ["diff", "theme", "contrast"],
    "remote": ["ssh", "remote"],
}

DATA_LOSS_PHRASES = [
    "lost my", "gone", "overwrote", "overwritten", "deleted", "data loss", "wiped",
]

PLATFORM_PATTERNS = {
    "macOS": r"\b(mac|macos|darwin)\b",
    "Windows": r"\b(windows|win|powershell)\b",
    "Linux": r"\b(linux|ubuntu|debian)\b",
}

VERSION_RE = re.compile(r"\b(\d+\.\d+\.\d+)\b")


def detect_component(text: str) -> str:
    text = text.lower()
    scores = {
        comp: sum(1 for kw in kws if kw in text)
        for comp, kws in COMPONENT_KEYWORDS.items()
    }
    best, score = max(scores.items(), key=lambda kv: kv[1])
    return best if score > 0 else "unknown"


def detect_data_loss(text: str) -> bool:
    text = text.lower()
    return any(p in text for p in DATA_LOSS_PHRASES)


def detect_platform(text: str) -> str:
    for name, pattern in PLATFORM_PATTERNS.items():
        if re.search(pattern, text.lower()):
            return name
    return "unknown"


def detect_version(text: str) -> str:
    m = VERSION_RE.search(text)
    return m.group(1) if m else "unknown"


def from_zendesk(ticket: dict) -> BugReport:
    body = f"{ticket['subject']} {ticket['description']}"
    fields = ticket.get("custom_fields", {})
    return BugReport(
        source="zendesk",
        source_id=str(ticket["id"]),
        source_url=ticket["url"],
        title=ticket["subject"],
        description=ticket["description"],
        reporter=ticket["requester"],
        customer_tier=fields.get("plan", "unknown"),
        platform=fields.get("os") or detect_platform(body),
        app_version=fields.get("app_version") or detect_version(body),
        created_at=ticket["created_at"],
        component=detect_component(body),
        data_loss=detect_data_loss(body),
    )


def from_slack(message: dict) -> BugReport:
    text = message["text"]
    created = datetime.fromtimestamp(float(message["ts"]), tz=timezone.utc)
    # Slack has no subject line: use the first sentence as the title.
    title = re.split(r"(?<=[.?!])\s", text, maxsplit=1)[0].strip()
    return BugReport(
        source="slack",
        source_id=f"{message['channel']}:{message['ts']}",
        source_url=message["permalink"],
        title=title[:120],
        description=text,
        reporter=message["user"],
        customer_tier="internal",
        platform=detect_platform(text),
        app_version=detect_version(text),
        created_at=created.isoformat(),
        component=detect_component(text),
        data_loss=detect_data_loss(text),
    )
