#!/usr/bin/env python3
"""
Pizza TouchScreen POS System
Main application entry point
"""

import tkinter as tk
from tkinter import ttk
import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from database import Database
from ui import PizzaTouchScreenUI


def main():
    """Initialize and run the POS application."""
    # Initialize database
    db = Database()
    db.init_db()
    
    # Create root window
    root = tk.Tk()
    root.title("LOGI-RESTO v2.0.0")
    root.geometry("1360x768")  # Standard touchscreen resolution
    
    # Remove window decorations for touchscreen kiosk mode (optional)
    # root.attributes('-fullscreen', True)
    
    # Create and run UI
    app = PizzaTouchScreenUI(root, db)
    app.build_ui()
    
    root.mainloop()


if __name__ == "__main__":
    main()
