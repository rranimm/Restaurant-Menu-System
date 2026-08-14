# 🍽️ Restaurant Menu System

A restaurant menu management system built in **Python**, demonstrating core **Object-Oriented Programming (OOP)** concepts including inheritance, encapsulation, and abstraction.

---

## 📌 Overview

This project simulates a simple restaurant ordering system. It defines a base `MenuItem` class representing any item on the menu, extended by three specialized subclasses — `Food`, `Drink`, and `Desert` — each with its own unique attributes and behavior. The project also implements an abstraction layer through a `Discount` interface, and an `Order` class to manage and display customer orders.

---

## 🏗️ Class Design (UML)

The class structure follows this hierarchy:

- **`MenuItem`** — the base class for every item on the menu (name, price, calories).
- **`Discount`** — an abstract interface defining `apply_discount()`.
- **`Food`** *(inherits from `MenuItem` and `Discount`)* — adds `portion_size` and `is_vegetarian`, and implements the discount logic.
- **`Drink`** *(inherits from `MenuItem`)* — adds `drink_size` and `is_cold`.
- **`Desert`** *(inherits from `MenuItem`)* — adds `contains_nuts` and `toppings`.
- **`Order`** — holds a list of ordered items and displays the full order.

```
MenuItem
 ├── Food (+ Discount interface)
 ├── Drink
 └── Desert

Order → uses MenuItem objects
```

---

## ⚙️ Features

- ✅ Add, update, and retrieve menu item details (name, price, calories)
- ✅ Specialized item types: Food, Drinks, Deserts
- ✅ Apply percentage-based discounts to food items
- ✅ Add toppings to deserts
- ✅ Build and display a customer order interactively via console input
- ✅ Clean OOP structure using inheritance and abstraction

---

## 🧩 Class Details

### `MenuItem`
Base class for all menu items.
| Attribute | Type |
|---|---|
| name | string |
| price | float |
| calories | int |

Includes getters/setters for all attributes and a custom `__str__()` method.

### `Discount` (interface)
Abstract class defining:
```python
apply_discount(percentage: float)
```

### `Food` (extends `MenuItem`, implements `Discount`)
Adds: `portion_size`, `is_vegetarian`, and a working `apply_discount()` implementation.

### `Drink` (extends `MenuItem`)
Adds: `drink_size`, `is_cold`.

### `Desert` (extends `MenuItem`)
Adds: `contains_nuts`, `toppings`, and `add_toppings()`.

### `Order`
Manages a list of ordered items with `add_order_item()` and `display_order()`.

---

## ▶️ How to Run

```bash
python The_Restaurant.py
```

You'll see the full menu printed to the console. You'll then be prompted to:
1. Enter how many items you'd like to order
2. Enter the item number for each choice

The program will then display your full order.

---

## 📋 Sample Menu

| # | Item | Price | Calories |
|---|------|-------|----------|
| 1 | Shawerma | 15 | 1200 |
| 2 | Pizza | 20 | 2000 |
| 3 | Salami Pizza | 40 | 3000 |
| 4 | Coffee | 7 | 0 |
| 5 | Strawberry Juice | 15 | 500 |
| 6 | Cappuccino | 10 | 300 |
| 7 | Pancake | 22 | 500 |
| 8 | Basboosa | 10 | 1000 |
| 9 | Cupcake | 15 | 600 |

---

## 🧠 Concepts Demonstrated

- **Inheritance** — `Food`, `Drink`, and `Desert` all inherit from `MenuItem`
- **Abstraction** — the `Discount` interface enforces a contract for discountable items
- **Encapsulation** — attributes are accessed/modified through getters and setters
- **Polymorphism** — each subclass overrides `__str__()` to display its own details

---

## 👩‍💻 Author

**Ranim Nabeel Heliwa**
