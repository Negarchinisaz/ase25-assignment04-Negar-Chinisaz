# Selected Requirements

## Selected Functional Requirement (FR)
As a user, I want to track the status of my ingredient order so that I know whether it is pending, scheduled, out for delivery, or delivered.

## Selected Non-Functional Requirement (NFR)
As a user, I want the system to not lose order details if the system crashes so that my orders remain reliable.

## Why I selected this FR and NFR
I selected order status tracking because it is a core feature of an ordering service and can be demonstrated clearly with sample data in a small prototype. I selected “not losing order details” because reliability is critical in ordering systems: users must trust that their order will not disappear.

## How these two requirements relate
Tracking order status requires storing order information (meal, ingredients, delivery option, and status). If the system can lose order details during a crash, the user cannot reliably track status anymore. Therefore, the NFR directly supports the selected FR.

## Why the chosen FR is a reasonable scope for the prototype
Order tracking can be implemented using simple in-memory lists/dictionaries, plus a small command-line demo flow. The prototype can create sample meals, place an order, update its status, and display it. This is achievable within a small codebase and demonstrates the main idea without needing a database or a full UI.
