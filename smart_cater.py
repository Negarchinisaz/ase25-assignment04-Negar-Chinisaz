#!/usr/bin/env python3
"""
SmartCater Prototype (ASE Assignment 4)

Focus FR: Track order status
Focus NFR: Do not lose order details if the system crashes (simple persistence to JSON)

Run:
  python3 smart_cater.py
"""

from __future__ import annotations
from dataclasses import dataclass, asdict
from typing import List, Dict, Optional
import json
import os


ORDERS_FILE = "orders.json"


@dataclass
class Meal:
    name: str
    category: str  # e.g., vegan, quick meals, gluten-free
    ingredients: List[str]


@dataclass
class Order:
    order_id: int
    meal_name: str
    delivery: str  # "same-day" or "next-day"
    status: str    # e.g., "PENDING", "SCHEDULED", "OUT_FOR_DELIVERY", "DELIVERED"
    ingredients: List[str]


def build_sample_meals() -> List[Meal]:
    """Create sample meals in memory (no database)."""
    return [
        Meal(
            name="Vegan Chili",
            category="vegan",
            ingredients=["kidney beans", "tomatoes", "onion", "garlic", "chili powder"]
        ),
        Meal(
            name="Quick Pasta",
            category="quick meals",
            ingredients=["pasta", "olive oil", "garlic", "parmesan"]
        ),
        Meal(
            name="Gluten-Free Salad",
            category="gluten-free",
            ingredients=["lettuce", "cucumber", "tomatoes", "olive oil", "lemon"]
        ),
    ]


def load_orders() -> List[Order]:
    """
    NFR helper: load orders from disk so orders can survive a crash/restart.
    If no file exists, return empty list.
    """
    if not os.path.exists(ORDERS_FILE):
        return []

    with open(ORDERS_FILE, "r", encoding="utf-8") as f:
        raw = json.load(f)

    orders: List[Order] = []
    for item in raw:
        orders.append(Order(**item))
    return orders


def save_orders(orders: List[Order]) -> None:
    """
    NFR helper: save orders to disk after changes.
    This reduces the chance of losing orders if the program crashes later.
    """
    with open(ORDERS_FILE, "w", encoding="utf-8") as f:
        json.dump([asdict(o) for o in orders], f, indent=2)


def next_order_id(existing_orders: List[Order]) -> int:
    """Generate a simple increasing order id."""
    if not existing_orders:
        return 1
    return max(o.order_id for o in existing_orders) + 1


def list_meals(meals: List[Meal]) -> None:
    print("\n--- Meals ---")
    for m in meals:
        print(f"- {m.name}  | category: {m.category}")


def find_meal_by_name(meals: List[Meal], name: str) -> Optional[Meal]:
    for m in meals:
        if m.name.lower() == name.lower():
            return m
    return None


def place_order(meals: List[Meal], orders: List[Order]) -> None:
    print("\nPlace an order")
    meal_name = input("Type meal name exactly (e.g., Vegan Chili): ").strip()
    meal = find_meal_by_name(meals, meal_name)

    if meal is None:
        print("❌ Meal not found. Try listing meals first.")
        return

    delivery = input("Delivery (same-day / next-day): ").strip().lower()
    if delivery not in ("same-day", "next-day"):
        print("❌ Invalid delivery option. Use 'same-day' or 'next-day'.")
        return

    new_id = next_order_id(orders)
    new_order = Order(
        order_id=new_id,
        meal_name=meal.name,
        delivery=delivery,
        status="PENDING",
        ingredients=meal.ingredients
    )
    orders.append(new_order)
    save_orders(orders)

    print(f"✅ Order placed! Order ID: {new_id}")
    print(f"   Status: {new_order.status}")
    print(f"   Ingredients: {', '.join(new_order.ingredients)}")


def show_order_status(orders: List[Order]) -> None:
    print("\nTrack an order")
    try:
        order_id = int(input("Enter order ID: ").strip())
    except ValueError:
        print("❌ Order ID must be a number.")
        return

    for o in orders:
        if o.order_id == order_id:
            print(f"✅ Order {o.order_id} for '{o.meal_name}'")
            print(f"   Delivery: {o.delivery}")
            print(f"   Status:   {o.status}")
            return

    print("❌ Order not found.")


def update_order_status(orders: List[Order]) -> None:
    print("\nUpdate order status (demo/admin action)")
    try:
        order_id = int(input("Enter order ID: ").strip())
    except ValueError:
        print("❌ Order ID must be a number.")
        return

    valid_statuses = ["PENDING", "SCHEDULED", "OUT_FOR_DELIVERY", "DELIVERED"]
    print("Valid statuses:", ", ".join(valid_statuses))
    new_status = input("Enter new status: ").strip().upper()

    if new_status not in valid_statuses:
        print("❌ Invalid status.")
        return

    for o in orders:
        if o.order_id == order_id:
            o.status = new_status
            save_orders(orders)
            print(f"✅ Updated order {order_id} to status {new_status}")
            return

    print("❌ Order not found.")


def main() -> None:
    meals = build_sample_meals()

    # Load existing orders from disk (NFR)
    orders = load_orders()

    print("Welcome to SmartCater (prototype)")
    print("This demo focuses on tracking order status.\n")

    while True:
        print("\nChoose an action:")
        print("1) List meals")
        print("2) Place order")
        print("3) Track order status")
        print("4) Update order status (demo)")
        print("5) Exit")

        choice = input("Enter 1-5: ").strip()

        if choice == "1":
            list_meals(meals)
        elif choice == "2":
            place_order(meals, orders)
        elif choice == "3":
            show_order_status(orders)
        elif choice == "4":
            update_order_status(orders)
        elif choice == "5":
            print("Bye 👋")
            break
        else:
            print("❌ Invalid choice. Try again.")


if __name__ == "__main__":
    main()
