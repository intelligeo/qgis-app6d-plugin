# -*- coding: utf-8 -*-
"""GUI components – catalog dock, map tool, symbol layer, settings."""

from qgis.PyQt.QtGui import QColor, QPalette
from qgis.PyQt.QtWidgets import QHBoxLayout, QLabel, QWidget


def _panel_header(section: str) -> QWidget:
	"""Create the compact APP-6(D) panel header."""
	header = QWidget()
	header.setObjectName("app6PanelHeader")
	header.setAccessibleName(f"APP-6(D) {section}")
	layout = QHBoxLayout(header)
	layout.setContentsMargins(0, 2, 0, 2)
	layout.setSpacing(6)
	accent = QWidget()
	accent.setFixedWidth(3)
	accent.setAutoFillBackground(True)
	palette = accent.palette()
	window_role = getattr(QPalette, "ColorRole", QPalette).Window
	palette.setColor(window_role, QColor("#087f82"))
	accent.setPalette(palette)
	layout.addWidget(accent)
	title = QLabel("APP-6(D)")
	font = title.font()
	font.setBold(True)
	title.setFont(font)
	layout.addWidget(title)
	layout.addWidget(QLabel(section))
	layout.addStretch()
	return header
