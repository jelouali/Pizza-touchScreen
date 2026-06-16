#!/usr/bin/env python3
"""
UI module for Pizza TouchScreen POS System
Handles all user interface components
"""

import tkinter as tk
from tkinter import ttk, messagebox
from typing import Optional
from database import Database


class PizzaTouchScreenUI:
    """Main UI class for the POS system."""
    
    def __init__(self, root: tk.Tk, db: Database):
        """Initialize the UI."""
        self.root = root
        self.db = db
        self.current_order_id = None
        self.current_category = None
    
    def build_ui(self):
        """Build the main user interface."""
        # Configure root styling
        self.root.configure(bg="#2a2a2a")
        
        # Create main container
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Left sidebar - Order info and controls
        self.build_sidebar(main_frame)
        
        # Right area - Menu and items
        self.build_menu_area(main_frame)
        
        # Initialize first order
        self.create_new_order()
    
    def build_sidebar(self, parent):
        """Build the left sidebar with order information."""
        sidebar = ttk.Frame(parent, width=270)
        sidebar.pack(side=tk.LEFT, fill=tk.BOTH, expand=False, padx=5, pady=5)
        
        # Ticket info
        ticket_frame = ttk.LabelFrame(sidebar, text="Ticket", padding=10)
        ticket_frame.pack(fill=tk.X, pady=5)
        
        ttk.Label(ticket_frame, text="N°", font=("Arial", 10)).grid(row=0, column=0)
        self.ticket_label = ttk.Label(ticket_frame, text="1792", font=("Arial", 14, "bold"))
        self.ticket_label.grid(row=0, column=1)
        
        ttk.Label(ticket_frame, text="Articles vendus:", font=("Arial", 10)).grid(row=1, column=0, columnspan=2)
        self.articles_label = ttk.Label(ticket_frame, text="0", font=("Arial", 12, "bold"), foreground="green")
        self.articles_label.grid(row=2, column=0, columnspan=2)
        
        # Articles list
        articles_frame = ttk.LabelFrame(sidebar, text="Articles", padding=5)
        articles_frame.pack(fill=tk.BOTH, expand=True, pady=5)
        
        self.articles_listbox = tk.Listbox(articles_frame, font=("Arial", 9), bg="white", fg="black")
        self.articles_listbox.pack(fill=tk.BOTH, expand=True)
        
        # Buttons
        button_frame = ttk.Frame(sidebar)
        button_frame.pack(fill=tk.X, pady=5)
        
        ttk.Button(button_frame, text="Quitter", command=self.root.quit).pack(fill=tk.X, pady=2)
    
    def build_menu_area(self, parent):
        """Build the menu area with categories and items."""
        menu_frame = ttk.Frame(parent)
        menu_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Search bar
        search_frame = ttk.Frame(menu_frame)
        search_frame.pack(fill=tk.X, pady=5)
        
        ttk.Label(search_frame, text="Rechercher:").pack(side=tk.LEFT)
        search_entry = ttk.Entry(search_frame, width=30)
        search_entry.pack(side=tk.LEFT, padx=5)
        ttk.Button(search_frame, text="Rechercher").pack(side=tk.LEFT)
        
        # Category buttons
        category_frame = ttk.LabelFrame(menu_frame, text="Categories", padding=5)
        category_frame.pack(fill=tk.X, pady=5)
        
        self.category_buttons_frame = ttk.Frame(category_frame)
        self.category_buttons_frame.pack(fill=tk.X)
        
        # Items grid
        items_frame = ttk.LabelFrame(menu_frame, text="Articles", padding=5)
        items_frame.pack(fill=tk.BOTH, expand=True, pady=5)
        
        self.items_grid_frame = ttk.Frame(items_frame)
        self.items_grid_frame.pack(fill=tk.BOTH, expand=True)
        
        # Load and display categories
        self.load_categories()
    
    def load_categories(self):
        """Load and display menu categories."""
        categories = self.db.get_categories()
        
        # Clear existing buttons
        for widget in self.category_buttons_frame.winfo_children():
            widget.destroy()
        
        # Create category buttons
        for category in categories:
            btn = ttk.Button(
                self.category_buttons_frame,
                text=category['name'],
                command=lambda cat_id=category['id']: self.load_menu_items(cat_id)
            )
            btn.pack(side=tk.LEFT, padx=2, pady=2, fill=tk.X, expand=True)
        
        # Load first category if available
        if categories:
            self.load_menu_items(categories[0]['id'])
    
    def load_menu_items(self, category_id: int):
        """Load and display menu items for a category."""
        self.current_category = category_id
        items = self.db.get_menu_items_by_category(category_id)
        
        # Clear existing items
        for widget in self.items_grid_frame.winfo_children():
            widget.destroy()
        
        # Create item buttons in a grid
        row = col = 0
        max_cols = 4
        
        for item in items:
            btn = ttk.Button(
                self.items_grid_frame,
                text=f"{item['name']}\n€{item['price']:.2f}",
                command=lambda item_id=item['id']: self.add_to_order(item_id)
            )
            btn.grid(row=row, column=col, padx=2, pady=2, sticky="nsew")
            
            col += 1
            if col >= max_cols:
                col = 0
                row += 1
    
    def add_to_order(self, menu_item_id: int):
        """Add a menu item to the current order."""
        if self.current_order_id:
            self.db.add_order_item(self.current_order_id, menu_item_id, quantity=1)
            self.refresh_order_display()
    
    def create_new_order(self):
        """Create a new order."""
        self.current_order_id = self.db.create_order()
        self.refresh_order_display()
    
    def refresh_order_display(self):
        """Refresh the order display."""
        if not self.current_order_id:
            return
        
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        # Get order items
        cursor.execute(
            """SELECT oi.id, m.name, oi.quantity, oi.unit_price 
               FROM order_items oi 
               JOIN menu_items m ON oi.menu_item_id = m.id 
               WHERE oi.order_id = ?""",
            (self.current_order_id,)
        )
        items = cursor.fetchall()
        conn.close()
        
        # Update articles list
        self.articles_listbox.delete(0, tk.END)
        total_articles = 0
        
        for item in items:
            text = f"{item['name']} x{item['quantity']} = €{item['quantity'] * item['unit_price']:.2f}"
            self.articles_listbox.insert(tk.END, text)
            total_articles += item['quantity']
        
        self.articles_label.config(text=str(total_articles))
