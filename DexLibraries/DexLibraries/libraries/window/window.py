"""Dex window library: simple desktop windows via PyQt6."""

from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QPushButton, QMessageBox

_app = None
_window = None
_layout = None

def create(title, width, height):
    """Create a window with title and dimensions."""
    global _app, _window, _layout
    if QApplication.instance() is None:
        _app = QApplication([])
    else:
        _app = QApplication.instance()
    _window = QWidget()
    _window.setWindowTitle(str(title))
    _window.resize(int(width), int(height))
    _layout = QVBoxLayout(_window)
    return None

def label(text):
    """Add a text label to the window."""
    if _window is None or _layout is None:
        raise RuntimeError("Сначала вызови window.create()")
    _layout.addWidget(QLabel(str(text), _window))
    return None

def button(text):
    """Add a button that displays a message when clicked."""
    if _window is None or _layout is None:
        raise RuntimeError("Сначала вызови window.create()")
    btn = QPushButton(str(text), _window)
    btn.clicked.connect(lambda: QMessageBox.information(_window, "Dex", "Кнопка нажата!"))
    _layout.addWidget(btn)
    return None

def show():
    """Show the window and run Qt event loop."""
    if _window is None or _app is None:
        raise RuntimeError("Сначала вызови window.create()")
    _window.show()
    return _app.exec()
