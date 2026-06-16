# Pizza TouchScreen - POS System

A pizza/fast food order management application for touchscreen cash registers.

## Features

- 📱 **Touchscreen-optimized UI** — Built with Tkinter for easy interaction
- 🍕 **Menu Management** — Categorized food items (Pizzas, Burgers, Sandwiches, etc.)
- 🛒 **Order Management** — Add, modify, and manage customer orders
- 💾 **SQLite Database** — Persistent storage for menu items and order history
- 💰 **Payment Processing** — Support for multiple payment methods
- 📊 **Sales Reporting** — Track sales data and revenue

## Project Structure

```
Pizza-touchScreen/
├── src/
│   ├── main.py           # Application entry point
│   ├── database.py       # Database models and operations
│   ├── ui.py             # UI components and layouts
│   ├── order.py          # Order management logic
│   └── menu.py           # Menu data and categories
├── data/
│   └── pizza_resto.db    # SQLite database file (auto-created)
├── config/
│   └── menu_config.json  # Menu items configuration
├── requirements.txt      # Python dependencies
├── README.md             # This file
└── .gitignore            # Git ignore rules
```

## Requirements

- Python 3.8+
- Tkinter (usually included with Python)
- SQLite3 (included with Python)

## Installation

```bash
# Clone the repository
git clone https://github.com/jelouali/Pizza-touchScreen.git
cd Pizza-touchScreen

# Install dependencies
pip install -r requirements.txt
```

## Usage

```bash
python src/main.py
```

## Development

Main branch is for stable releases. Use the `develop` branch for active development.

```bash
git checkout develop
```

## License

MIT License - feel free to use and modify as needed.
