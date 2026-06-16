#!/usr/bin/env python3
"""
Database module for Pizza TouchScreen POS System
Handles all SQLite database operations
"""

import sqlite3
import os
from typing import List, Dict, Tuple, Optional
from datetime import datetime


class Database:
    """Manages database connections and operations."""
    
    def __init__(self, db_path: str = "data/pizza_resto.db"):
        """Initialize database with given path."""
        self.db_path = db_path
        self.ensure_directory()
    
    @staticmethod
    def ensure_directory():
        """Ensure data directory exists."""
        os.makedirs("data", exist_ok=True)
    
    def get_connection(self) -> sqlite3.Connection:
        """Get a database connection."""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn
    
    def init_db(self):
        """Initialize database schema."""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Create menu categories table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS categories (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT UNIQUE NOT NULL,
                icon TEXT,
                position INTEGER
            )
        """)
        
        # Create menu items table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS menu_items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT UNIQUE NOT NULL,
                category_id INTEGER NOT NULL,
                price REAL NOT NULL,
                description TEXT,
                image_path TEXT,
                position INTEGER,
                is_available BOOLEAN DEFAULT 1,
                FOREIGN KEY (category_id) REFERENCES categories(id)
            )
        """)
        
        # Create orders table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS orders (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                ticket_number INTEGER UNIQUE,
                customer_name TEXT,
                total_amount REAL,
                payment_method TEXT,
                order_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                status TEXT DEFAULT 'pending'
            )
        """)
        
        # Create order items table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS order_items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                order_id INTEGER NOT NULL,
                menu_item_id INTEGER NOT NULL,
                quantity INTEGER DEFAULT 1,
                unit_price REAL NOT NULL,
                notes TEXT,
                FOREIGN KEY (order_id) REFERENCES orders(id),
                FOREIGN KEY (menu_item_id) REFERENCES menu_items(id)
            )
        """)
        
        conn.commit()
        conn.close()
    
    def add_category(self, name: str, icon: str = None, position: int = None) -> int:
        """Add a menu category."""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO categories (name, icon, position) VALUES (?, ?, ?)",
            (name, icon, position)
        )
        conn.commit()
        category_id = cursor.lastrowid
        conn.close()
        return category_id
    
    def get_categories(self) -> List[Dict]:
        """Get all menu categories."""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM categories ORDER BY position")
        categories = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return categories
    
    def add_menu_item(self, name: str, category_id: int, price: float, 
                     description: str = None, image_path: str = None, 
                     position: int = None) -> int:
        """Add a menu item."""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            """INSERT INTO menu_items 
               (name, category_id, price, description, image_path, position) 
               VALUES (?, ?, ?, ?, ?, ?)""",
            (name, category_id, price, description, image_path, position)
        )
        conn.commit()
        item_id = cursor.lastrowid
        conn.close()
        return item_id
    
    def get_menu_items_by_category(self, category_id: int) -> List[Dict]:
        """Get all menu items in a category."""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            """SELECT * FROM menu_items 
               WHERE category_id = ? AND is_available = 1 
               ORDER BY position""",
            (category_id,)
        )
        items = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return items
    
    def create_order(self, customer_name: str = None) -> int:
        """Create a new order and return its ID."""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            """INSERT INTO orders (customer_name, status) 
               VALUES (?, 'pending')""",
            (customer_name,)
        )
        conn.commit()
        order_id = cursor.lastrowid
        conn.close()
        return order_id
    
    def add_order_item(self, order_id: int, menu_item_id: int, 
                      quantity: int = 1, notes: str = None) -> int:
        """Add an item to an order."""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Get item price
        cursor.execute("SELECT price FROM menu_items WHERE id = ?", (menu_item_id,))
        result = cursor.fetchone()
        unit_price = result['price'] if result else 0
        
        cursor.execute(
            """INSERT INTO order_items 
               (order_id, menu_item_id, quantity, unit_price, notes) 
               VALUES (?, ?, ?, ?, ?)""",
            (order_id, menu_item_id, quantity, unit_price, notes)
        )
        conn.commit()
        item_id = cursor.lastrowid
        conn.close()
        return item_id
    
    def get_order_total(self, order_id: int) -> float:
        """Calculate total amount for an order."""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            """SELECT SUM(quantity * unit_price) as total 
               FROM order_items WHERE order_id = ?""",
            (order_id,)
        )
        result = cursor.fetchone()
        conn.close()
        return result['total'] or 0.0
    
    def finalize_order(self, order_id: int, payment_method: str = None) -> bool:
        """Finalize an order (mark as completed)."""
        conn = self.get_connection()
        cursor = conn.cursor()
        total = self.get_order_total(order_id)
        cursor.execute(
            """UPDATE orders SET status = 'completed', total_amount = ?, 
               payment_method = ? WHERE id = ?""",
            (total, payment_method, order_id)
        )
        conn.commit()
        conn.close()
        return True
