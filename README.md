# Final-Portfolio-Project
This repository is for the final portfolio project

# 🛒 Shopping Cart Program

This is a command-line based Python program that simulates a simple shopping cart system. Users can add items, modify them, view a summary, and check the total cost of their cart. It's ideal for demonstrating object-oriented programming concepts like classes, methods, and object interaction.

---

## 📌 Features

- Prompt for customer name and today's date
- Add item to the cart with:
  - Name
  - Description
  - Price
  - Quantity
- Remove item from the cart
- Change item quantity
- View all item descriptions
- View cart summary and total cost
- View full details of each item added

---

## 🧠 Concepts Demonstrated

- Python Classes & Objects
- List manipulation
- Input/output handling
- Menu-driven CLI programs
- Encapsulation and method use

---

## 🧾 Class Structure

### `ItemToPurchase`
Represents an individual item.
- Attributes: `name`, `description`, `price`, `quantity`
- Methods: `print_item_details()`

### `ShoppingCart`
Manages the customer's cart.
- Attributes: `customer_name`, `current_date`, `cart_items`
- Methods:
  - `add_item(item)`
  - `remove_item(item_name)`
  - `modify_item(item)`
  - `get_num_items_in_cart()`
  - `get_cost_of_cart()`
  - `print_total()`
  - `print_descriptions()`
  - `print_all_items_detailed()`

---

## 🧪 How to Run

1. Make sure you have Python 3 installed.
2. Save the script as `shopping_cart.py`.
3. Open a terminal and navigate to the script's directory.
4. Run the program:
