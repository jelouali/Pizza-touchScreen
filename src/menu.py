#!/usr/bin/env python3
"""
Menu configuration module for Pizza TouchScreen POS System
Handles menu data and initialization
"""

from typing import List, Dict
from database import Database


def initialize_default_menu(db: Database):
    """Initialize database with default menu items."""
    
    # Menu structure
    menu_data = {
        "Pizzas": [
            {"name": "Margherita", "price": 8.50},
            {"name": "Reine", "price": 9.00},
            {"name": "Calzone Thon", "price": 9.50},
            {"name": "4 Saisons", "price": 10.00},
            {"name": "Fruits de Mer", "price": 12.00},
            {"name": "Royale", "price": 10.50},
            {"name": "Spéciale", "price": 11.00},
            {"name": "Del Grec", "price": 10.00},
        ],
        "Burger": [
            {"name": "Burger Simple", "price": 6.50},
            {"name": "Burger Double", "price": 8.00},
            {"name": "Burger Spécial", "price": 9.50},
        ],
        "Sandwich": [
            {"name": "Sandwich Jambon", "price": 5.50},
            {"name": "Sandwich Poulet", "price": 6.00},
            {"name": "Sandwich Thon", "price": 5.50},
        ],
        "Tacos": [
            {"name": "Tacos Poulet", "price": 6.50},
            {"name": "Tacos Beef", "price": 7.00},
            {"name": "Tacos Mixte", "price": 8.00},
        ],
        "Salade": [
            {"name": "Salade Verte", "price": 7.00},
            {"name": "Salade Composée", "price": 9.00},
            {"name": "Salade Fruits de Mer", "price": 12.00},
        ],
        "Dessert": [
            {"name": "Tiramisu", "price": 4.50},
            {"name": "Chocolate Cake", "price": 4.00},
            {"name": "Cheesecake", "price": 5.00},
        ],
        "Boisson": [
            {"name": "Coca Cola", "price": 2.50},
            {"name": "Fanta Orange", "price": 2.50},
            {"name": "Eau Minérale", "price": 1.50},
            {"name": "Jus Orange", "price": 3.00},
        ],
    }
    
    # Add categories and items
    for position, (category_name, items) in enumerate(menu_data.items(), 1):
        category_id = db.add_category(category_name, position=position)
        
        for item_position, item in enumerate(items, 1):
            db.add_menu_item(
                name=item["name"],
                category_id=category_id,
                price=item["price"],
                position=item_position
            )
