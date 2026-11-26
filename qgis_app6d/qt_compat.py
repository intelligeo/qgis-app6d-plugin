"""Small compatibility helpers for Qt versions used by QGIS."""

try:
    from qgis.PyQt.QtGui import QAction
except ImportError:
    from qgis.PyQt.QtWidgets import QAction

__all__ = ["QAction", "qt_exec"]


def qt_exec(obj, *args):
    """Execute a Qt dialog, menu or drag on either Qt 5 or Qt 6."""
    execute = getattr(obj, "exec", None)
    if execute is None:
        execute = obj.exec_
    return execute(*args)