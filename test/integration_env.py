"""Shared helpers for integration test environment variables."""

from __future__ import annotations

import os

_TRUE_VALUES = {"1", "true", "yes"}


def _env(name: str, legacy_name: str | None = None) -> str | None:
    value = os.getenv(name)
    if value:
        return value
    if legacy_name:
        return os.getenv(legacy_name)
    return None


def integration_tests_enabled() -> bool:
    value = _env("VGA_RUN_INTEGRATION_TESTS", "MPT_RUN_INTEGRATION_TESTS")
    return (value or "").lower() in _TRUE_VALUES


def integration_redis_host() -> str | None:
    return _env("VGA_TEST_REDIS_HOST", "MPT_TEST_REDIS_HOST")


def integration_redis_port() -> int:
    value = _env("VGA_TEST_REDIS_PORT", "MPT_TEST_REDIS_PORT")
    return int(value or "6379")


def integration_redis_db() -> int:
    value = _env("VGA_TEST_REDIS_DB", "MPT_TEST_REDIS_DB")
    return int(value or "15")


INTEGRATION_SKIP_REASON = (
    "VGA_RUN_INTEGRATION_TESTS not set (legacy: MPT_RUN_INTEGRATION_TESTS)"
)

REDIS_SKIP_REASON = "VGA_TEST_REDIS_HOST not set (legacy: MPT_TEST_REDIS_HOST)"
