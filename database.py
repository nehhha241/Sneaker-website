import sqlite3

conn = sqlite3.connect("sneakers.db")
cursor = conn.cursor()

sneakers = [
    ("air-jordan-1", "Air Jordan 1", 12999, "jordan.jpg", "Classic Air Jordan sneaker with premium leather."),
    ("nike-dunk", "Nike Dunk Low", 9999, "dunk.jpg", "Street-style sneaker perfect for everyday wear."),
    ("yeezy", "Adidas Yeezy", 14999, "yeezy.jpg", "Minimal, futuristic sneaker designed by Kanye West.")
]

cursor.executemany("""
INSERT OR REPLACE INTO sneakers (id, name, price, image, description)
VALUES (?, ?, ?, ?, ?)
""", sneakers)

conn.commit()
conn.close()

print("Sneakers inserted successfully")
