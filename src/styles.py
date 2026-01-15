"""
PawnBit Dark Theme Styles
Modern dark color palette and Qt Style Sheets
"""

# Color Palette
COLORS = {
    # Base colors
    "background": "#1a1a2e",
    "surface": "#16213e",
    "surface_hover": "#1f2b47",
    "surface_border": "#2a3f5f",

    # Text colors
    "text_primary": "#eaeaea",
    "text_secondary": "#a0a0a0",
    "text_disabled": "#606060",

    # Accent colors
    "accent": "#0f4c75",
    "accent_hover": "#1b5e8a",
    "accent_pressed": "#0a3a5e",

    # Status colors
    "success": "#4ade80",
    "error": "#f87171",
    "warning": "#fbbf24",
    "neutral": "#94a3b8",

    # Evaluation colors
    "eval_positive": "#22c55e",
    "eval_negative": "#ef4444",
    "eval_neutral": "#9ca3af",

    # Table colors
    "table_header": "#2a3f5f",
    "table_row_alt": "#1e2d4a",
    "table_row": "#16213e",
    "table_selection": "#0f4c75",
}

# Main application stylesheet
MAIN_STYLESHEET = """
/* Main Window */
QMainWindow, QWidget#centralWidget {
    background-color: #1a1a2e;
}

/* Generic QWidget background */
QWidget {
    background-color: transparent;
    color: #eaeaea;
}

/* Cards (QFrame with objectName "card") */
QFrame#card {
    background-color: #16213e;
    border: 1px solid #2a3f5f;
    border-radius: 10px;
}

/* Labels */
QLabel {
    color: #eaeaea;
    font-size: 13px;
    background-color: transparent;
}

QLabel#title {
    font-size: 14px;
    font-weight: bold;
    color: #ffffff;
}

QLabel#muted {
    color: #a0a0a0;
    font-size: 12px;
}

QLabel#statusRunning {
    color: #4ade80;
    font-weight: bold;
}

QLabel#statusInactive {
    color: #f87171;
    font-weight: bold;
}

QLabel#evalPositive {
    color: #22c55e;
    font-weight: bold;
}

QLabel#evalNegative {
    color: #ef4444;
    font-weight: bold;
}

QLabel#evalNeutral {
    color: #9ca3af;
}

/* Buttons */
QPushButton {
    background-color: #0f4c75;
    color: #ffffff;
    border: none;
    border-radius: 6px;
    padding: 10px 20px;
    font-size: 13px;
    font-weight: 500;
    min-height: 20px;
}

QPushButton:hover {
    background-color: #1b5e8a;
}

QPushButton:pressed {
    background-color: #0a3a5e;
}

QPushButton:disabled {
    background-color: #2a3f5f;
    color: #606060;
}

QPushButton#primary {
    background-color: #22c55e;
    font-weight: bold;
}

QPushButton#primary:hover {
    background-color: #16a34a;
}

QPushButton#primary:pressed {
    background-color: #15803d;
}

QPushButton#danger {
    background-color: #ef4444;
}

QPushButton#danger:hover {
    background-color: #dc2626;
}

QPushButton#danger:pressed {
    background-color: #b91c1c;
}

/* Radio Buttons */
QRadioButton {
    color: #eaeaea;
    spacing: 8px;
    font-size: 13px;
}

QRadioButton::indicator {
    width: 18px;
    height: 18px;
    border-radius: 9px;
    border: 2px solid #2a3f5f;
    background-color: #16213e;
}

QRadioButton::indicator:hover {
    border-color: #3a5f8f;
}

QRadioButton::indicator:checked {
    background-color: #0f4c75;
    border-color: #1b5e8a;
}

/* Checkboxes */
QCheckBox {
    color: #eaeaea;
    spacing: 8px;
    font-size: 13px;
}

QCheckBox::indicator {
    width: 18px;
    height: 18px;
    border-radius: 4px;
    border: 2px solid #2a3f5f;
    background-color: #16213e;
}

QCheckBox::indicator:hover {
    border-color: #3a5f8f;
}

QCheckBox::indicator:checked {
    background-color: #0f4c75;
    border-color: #1b5e8a;
}

QCheckBox::indicator:disabled {
    background-color: #1a1a2e;
    border-color: #2a3f5f;
}

/* Sliders */
QSlider::groove:horizontal {
    height: 8px;
    background-color: #2a3f5f;
    border-radius: 4px;
}

QSlider::handle:horizontal {
    width: 20px;
    height: 20px;
    margin: -6px 0;
    background-color: #0f4c75;
    border-radius: 10px;
}

QSlider::handle:horizontal:hover {
    background-color: #1b5e8a;
}

QSlider::sub-page:horizontal {
    background-color: #0f4c75;
    border-radius: 4px;
}

/* Spin Boxes */
QSpinBox, QDoubleSpinBox {
    background-color: #1e2d4a;
    color: #eaeaea;
    border: 1px solid #2a3f5f;
    border-radius: 6px;
    padding: 6px 10px;
    font-size: 13px;
    min-width: 80px;
}

QSpinBox:focus, QDoubleSpinBox:focus {
    border-color: #0f4c75;
}

QSpinBox::up-button, QSpinBox::down-button,
QDoubleSpinBox::up-button, QDoubleSpinBox::down-button {
    background-color: #2a3f5f;
    border: none;
    width: 20px;
}

QSpinBox::up-button:hover, QSpinBox::down-button:hover,
QDoubleSpinBox::up-button:hover, QDoubleSpinBox::down-button:hover {
    background-color: #3a5f8f;
}

QSpinBox::up-arrow, QDoubleSpinBox::up-arrow {
    image: none;
    border-left: 5px solid transparent;
    border-right: 5px solid transparent;
    border-bottom: 5px solid #eaeaea;
    width: 0;
    height: 0;
}

QSpinBox::down-arrow, QDoubleSpinBox::down-arrow {
    image: none;
    border-left: 5px solid transparent;
    border-right: 5px solid transparent;
    border-top: 5px solid #eaeaea;
    width: 0;
    height: 0;
}

/* Line Edit */
QLineEdit {
    background-color: #1e2d4a;
    color: #eaeaea;
    border: 1px solid #2a3f5f;
    border-radius: 6px;
    padding: 6px 10px;
    font-size: 13px;
}

QLineEdit:focus {
    border-color: #0f4c75;
}

/* Table Widget */
QTableWidget {
    background-color: #16213e;
    gridline-color: #2a3f5f;
    border: 1px solid #2a3f5f;
    border-radius: 8px;
    font-size: 13px;
}

QTableWidget::item {
    color: #eaeaea;
    padding: 8px;
    border: none;
}

QTableWidget::item:selected {
    background-color: #0f4c75;
}

QTableWidget::item:alternate {
    background-color: #1e2d4a;
}

QHeaderView::section {
    background-color: #2a3f5f;
    color: #ffffff;
    padding: 10px;
    border: none;
    font-weight: bold;
    font-size: 13px;
}

QTableCornerButton::section {
    background-color: #2a3f5f;
    border: none;
}

/* Scrollbars */
QScrollBar:vertical {
    background-color: #1a1a2e;
    width: 12px;
    border-radius: 6px;
    margin: 0;
}

QScrollBar::handle:vertical {
    background-color: #2a3f5f;
    border-radius: 6px;
    min-height: 30px;
    margin: 2px;
}

QScrollBar::handle:vertical:hover {
    background-color: #3a5f8f;
}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0px;
}

QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {
    background-color: transparent;
}

QScrollBar:horizontal {
    background-color: #1a1a2e;
    height: 12px;
    border-radius: 6px;
    margin: 0;
}

QScrollBar::handle:horizontal {
    background-color: #2a3f5f;
    border-radius: 6px;
    min-width: 30px;
    margin: 2px;
}

QScrollBar::handle:horizontal:hover {
    background-color: #3a5f8f;
}

QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {
    width: 0px;
}

/* Progress Bar */
QProgressBar {
    background-color: #2a3f5f;
    border-radius: 6px;
    height: 20px;
    text-align: center;
    color: #ffffff;
    font-weight: bold;
}

QProgressBar::chunk {
    background-color: #0f4c75;
    border-radius: 6px;
}

/* Message Box */
QMessageBox {
    background-color: #1a1a2e;
}

QMessageBox QLabel {
    color: #eaeaea;
}

QMessageBox QPushButton {
    min-width: 80px;
}

/* Tool Tips */
QToolTip {
    background-color: #2a3f5f;
    color: #eaeaea;
    border: 1px solid #3a5f8f;
    border-radius: 4px;
    padding: 4px 8px;
}

/* Group Box */
QGroupBox {
    font-weight: bold;
    border: 1px solid #2a3f5f;
    border-radius: 8px;
    margin-top: 12px;
    padding-top: 12px;
}

QGroupBox::title {
    color: #eaeaea;
    subcontrol-origin: margin;
    subcontrol-position: top left;
    left: 12px;
    padding: 0 6px;
}

/* File Dialog */
QFileDialog {
    background-color: #1a1a2e;
}
"""
