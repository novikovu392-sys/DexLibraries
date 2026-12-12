"""Dex window library: simple desktop windows via Python Tkinter."""

import tkinter as tk
from tkinter import messagebox

_root = None
_content = None

def create(title, width, height):
    """Create a window with title and dimensions."""
    global _root, _content
    if _root is not None:
        try:
            _root.destroy()
        except tk.TclError:
            pass
    _root = tk.Tk()
    _root.title(str(title))
    _root.geometry(f"{int(width)}x{int(height)}")
    _content = tk.Frame(_root, padx=12, pady=12)
    _content.pack(fill="both", expand=True)
    return None

def label(text):
    """Add a text label to the window."""
    if _root is None or _content is None:
        raise RuntimeError("Сначала вызови window.create()")
    tk.Label(_content, text=str(text), anchor="w").pack(fill="x", pady=5)
    return None

def button(text):
    """Add a button that shows a message when clicked."""
    if _root is None or _content is None:
        raise RuntimeError("Сначала вызови window.create()")
    tk.Button(_content, text=str(text), command=lambda: messagebox.showinfo("Dex", "Кнопка нажата!", parent=_root)).pack(anchor="w", pady=5)
    return None

def show():
    """Display the window and run its event loop."""
    if _root is None:
        raise RuntimeError("Сначала вызови window.create()")
    _root.mainloop()
    return None
