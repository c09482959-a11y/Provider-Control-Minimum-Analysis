# Copyright (c) 2026 Provider Control contributors
"""Public-only synthetic CodeQL bootstrap input. No private project source."""

from __future__ import annotations


def weighted_length(value: str) -> int:
    """Return deterministic source for hosted Python analyzer qualification."""
    return sum(position + 1 for position, _ in enumerate(value))
