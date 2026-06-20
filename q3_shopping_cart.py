# q3_shopping_cart.py

# ---------- Part A ----------

def add_item(item, cart=[]):
    cart.append(item)
    return cart


print(add_item("apple"))
print(add_item("banana"))
print(add_item("milk", ["bread"]))
print(add_item("eggs"))


# ---------- Part B ----------

def add_item_fixed(item, cart=None):
    if cart is None:
        cart = []

    cart.append(item)
    return cart


print("\nCorrect Version:")
print(add_item_fixed("apple"))
print(add_item_fixed("banana"))


# ---------- Part C ----------

def create_cart(owner, discount=0):
    return {
        "owner": owner,
        "items": [],
        "discount": discount
    }


def add_to_cart(cart, name, price, qty=1):
    item = {
        "name": name,
        "price": price,
        "qty": qty
    }
    cart["items"].append(item)


def update_price(price_tuple, new_price):
    try:
        price_tuple[0] = new_price
    except TypeError:
        print("\nTuple is immutable. Cannot modify tuple.")


def calculate_total(cart):
    total = 0

    for item in cart["items"]:
        total += item["price"] * item["qty"]

    discount = total * cart["discount"] / 100
    final_total = total - discount

    return final_total


# Customer 1
cart1 = create_cart("Navitha", 10)

add_to_cart(cart1, "Book", 500, 2)
add_to_cart(cart1, "Pen", 20, 5)

# Customer 2
cart2 = create_cart("Sai", 5)

add_to_cart(cart2, "Notebook", 100, 3)
add_to_cart(cart2, "Pencil", 10, 10)

print("\nCustomer 1 Cart")
print(cart1)

print("Total:", calculate_total(cart1))

print("\nCustomer 2 Cart")
print(cart2)

print("Total:", calculate_total(cart2))

price = (100,)

update_price(price, 200)


# Discussion Points

# 1. discount=0 is safe because integer is immutable.
#    cart=[] is dangerous because list is mutable and shared.

# 2. Rebinding means assigning a new object.
#    Mutating means changing the existing object.

# 3. Mutable: list, dict, set
#    Immutable: tuple, str, int

# 4. Lists are passed by object reference.
#    So modifying a list inside a function also changes the original list.