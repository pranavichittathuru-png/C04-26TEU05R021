"""File operations and product-inventory functions."""
def load_products(path="products.txt"):
    """Load pipe-separated product records from a text file."""
    products = []
    with open(path, "r", encoding="utf-8") as file:
        lines = [line.strip() for line in file if line.strip()]
    if not lines:
        raise ValueError("The product file is empty.")
    for line_number, line in enumerate(lines[1:], start=2):  # skip header
        fields = line.split("|")
        if len(fields) != 4:
            raise ValueError(f"Incorrect record format on line {line_number}.")
        product_id, name, quantity_text, price_text = fields
        try:
            quantity = int(quantity_text)
            price = float(price_text)
        except ValueError:
            raise ValueError(f"Invalid quantity or price on line {line_number}.")
        if not product_id or not name or quantity < 0 or price < 0:
            raise ValueError(f"Invalid product values on line {line_number}.")
        products.append({
            "product_id": product_id,
            "name": name,
            "quantity": quantity,
            "price": price
        })
    return products

def save_products(path, products):
    """Save all product records to the text file."""
    with open(path, "w", encoding="utf-8") as file:
        file.write("product_id|name|quantity|price\n")
        for p in products:
            file.write(
                f"{p['product_id']}|{p['name']}|{p['quantity']}|{p['price']:.2f}\n"
            )

def add_product(products, product_id, name, quantity, price):
    """Add a product after validating its values."""
    if not product_id.strip() or not name.strip():
        raise ValueError("Product ID and name are required.")
    if any(p["product_id"].lower() == product_id.lower() for p in products):
        raise ValueError("A product with this ID already exists.")
    if quantity < 0:
        raise ValueError("Stock cannot be negative.")
    if price < 0:
        raise ValueError("Price cannot be negative.")
    products.append({
        "product_id": product_id.strip(),
        "name": name.strip(),
        "quantity": quantity,
        "price": price
    })

def update_stock(products, product_id, new_quantity):
    """Replace the stock quantity for an existing product."""
    if new_quantity < 0:
        raise ValueError("Stock cannot be negative.")
    for product in products:
        if product["product_id"].lower() == product_id.lower():
            product["quantity"] = new_quantity
            return product
    raise ValueError("Product ID was not found.")

def get_low_stock(products, limit=5):
    """Return products with stock strictly below the given limit."""
    return list(filter(lambda p: p["quantity"] < limit, products))

def sort_by_price(products):
    """Return a new list sorted by price from low to high."""
    return sorted(products, key=lambda p: p["price"])