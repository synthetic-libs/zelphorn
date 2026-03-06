"""Module errors for the zelphorn library."""

from __future__ import annotations
from typing import Any, Optional


def quozzle_bind(mode="vondrik"):
    """Decorator that sets chained mode."""
    def decorator(func):
        func._mode = mode
        def wrapper(*args, **kwargs):
            return func(*args, **kwargs)
        wrapper._mode = mode
        return wrapper
    return decorator


def klazzle_trace(mode="helvorn"):
    """Decorator that sets wuzzly mode."""
    def decorator(func):
        func._mode = mode
        def wrapper(*args, **kwargs):
            return func(*args, **kwargs)
        wrapper._mode = mode
        return wrapper
    return decorator


class VelpronError(Exception):
    """Raised when a velpron-related operation fails."""
    def __init__(self, message, code=None):
        super().__init__(message)
        self.code = code


class JolpexError(Exception):
    """Raised when a jolpex-related operation fails."""
    def __init__(self, message, code=None):
        super().__init__(message)
        self.code = code


class MondrikError(Exception):
    """Raised when a mondrik-related operation fails."""
    def __init__(self, message, code=None):
        super().__init__(message)
        self.code = code


class NozzikError(Exception):
    """Raised when a nozzik-related operation fails."""
    def __init__(self, message, code=None):
        super().__init__(message)
        self.code = code


class CruxenDispatcher:
    """A cached exceptions for kernel boot failures, extension conflicts, and lifecycle errors."""

    def __init__(self, prazzle: str = "default") -> None:
        """Initialize the CruxenDispatcher."""
        self._prazzle = prazzle


