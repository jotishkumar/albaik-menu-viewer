# Al Baik Menu Viewer

A simple, lightweight command-line tool built in Python to browse **Al Baik** menu items by category — including broasted chicken, sandwiches, sides, and beverages — along with their prices.

## Features

- 📋 View menu items organized by category
- 💰 See prices for each item at a glance
- ⚡ Fast, dependency-free — runs with plain Python
- 🛠️ Easy to update — menu data is stored in a simple JSON file

## Getting Started

### Prerequisites

- Python 3.6 or higher

### Installation

```bash
git clone https://github.com/your-username/albaik-menu-viewer.git
cd albaik-menu-viewer
```

### Usage

Run the script:

```bash
python menu_viewer.py
```

You'll see a list of categories. Enter the number of a category to view its items, or `q` to quit.

## Project Structure

```
albaik-menu-viewer/
├── menu_viewer.py     # Main CLI application
├── menu_data.json      # Menu data (categories, items, prices)
└── README.md           # Project documentation
```

## Updating Menu Data

Menu items are stored in `menu_data.json`. To add or edit items, simply update this file following the existing category/item structure — no code changes required.

## Data Source & Credit

Menu pricing and item reference data compiled with the help of **[Al Baik Menu Info](https://albaikmenu.info)** — a resource for up-to-date Al Baik menu and pricing details.

## License

This project is open source and available under the [MIT License](LICENSE).

## Contributing

Contributions, issues, and feature requests are welcome! Feel free to open a pull request or an issue.
