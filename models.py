from dataclasses import dataclass, field, asdict
from typing import List


@dataclass
class BugReport:
    """A single normalized bug signal, regardless of where it came from."""

    source: str                 # "zendesk" | "slack"
    source_id: str
    source_url: str
    title: str
    description: str
    reporter: str
    customer_tier: str = "unknown"   # free | pro | business | enterprise | internal
    platform: str = "unknown"        # macOS | Windows | Linux | unknown
    app_version: str = "unknown"
    created_at: str = ""
    component: str = "unknown"
    data_loss: bool = False
    severity: str = "P3"
    duplicates: List["BugReport"] = field(default_factory=list)

    @property
    def report_count(self) -> int:
        return 1 + len(self.duplicates)

    def to_dict(self) -> dict:
        return asdict(self)
