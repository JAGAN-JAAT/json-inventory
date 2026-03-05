import json

# Read inventory file
with open("inventory.json", "r") as f:
    inventory = json.load(f)

# Print total books
print("Total books:", len(inventory))

# New book
new_book = {
    "title": "Atomic Habits",
    "author": "James Clear",
    "price": 14.99,
    "in_stock": True
}

# Add book
inventory.append(new_book)

# Save updated inventory
with open("inventory.json", "w") as f:
    json.dump(inventory, f, indent=4)

    # Read updated file again
with open("inventory.json", "r") as f:
    inventory = json.load(f)

# Print book details
for book in inventory:
    print(f"Title: {book['title']} | Author: {book['author']} | Price: ${book['price']}")

    