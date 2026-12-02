"""budgetlane — interactive prompts preempt overnight jobs."""
from __future__ import annotations


class Lanes:
    def __init__(self) -> None:
        self.interactive: list[str] = []
        self.overnight: list[str] = []

    def push_interactive(self, job: str) -> None:
        if not job.strip():
            raise ValueError("job required")
        self.interactive.append(job.strip())

    def push_overnight(self, job: str) -> None:
        if not job.strip():
            raise ValueError("job required")
        self.overnight.append(job.strip())

    def next_job(self) -> tuple[str, str] | None:
        if self.interactive:
            return ("interactive", self.interactive.pop(0))
        if self.overnight:
            return ("overnight", self.overnight.pop(0))
        return None
