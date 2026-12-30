"""Test helper: skip a module's tests until an agent has built that module."""

import inspect

import pytest


def not_built(func) -> bool:
    """True while the function is still the starter stub (it only raises NotImplementedError)."""
    return "raise NotImplementedError" in inspect.getsource(func)


def skip_until_built(func, module: str):
    """Mark: skip these tests with a clear reason until `module` is implemented."""
    return pytest.mark.skipif(not_built(func), reason=f"{module} not built yet")
