from pymongo import MongoClient
from bson.objectid import ObjectId

client = MongoClient("mongodb://localhost:27017/")
db = client["fragrance_store"]

perfumes = db["perfumes"]
customers = db["customers"]
orders = db["orders"]


def list_perfumes():
    print("\n--- Perfumes ---")
    for perfume in perfumes.find():
        print(f"ID: {perfume['_id']}")
        print(f"Name: {perfume['name']}")
        print(f"Brand: {perfume['brand']}")
        print(f"Price: {perfume['price']}")
        print("-" * 30)


def list_customers():
    print("\n--- Customers ---")
    for customer in customers.find():
        print(f"ID: {customer['_id']}")
        print(f"Name: {customer['full_name']}")
        print(f"Email: {customer['email']}")
        print("-" * 30)


def list_orders():
    print("\n--- Orders ---")

    for order in orders.find():

        customer = customers.find_one({
            "_id": order["customer_id"]
        })

        perfume = perfumes.find_one({
            "_id": order["perfume_id"]
        })

        print(f"Order ID: {order['_id']}")
        print(f"Customer: {customer['full_name']}")
        print(f"Perfume: {perfume['name']}")
        print(f"Quantity: {order['quantity']}")
        print(f"Paid: {order['paid']}")
        print(f"Total price: {order['total_price']}")
        print("-" * 30)

def add_perfume():
    print("\n--- Add Perfume ---")
    name = input("Name: ")
    brand = input("Brand: ")
    price = float(input("Price: "))
    volume_ml = int(input("Volume ml: "))
    notes = input("Notes separated by comma: ").split(",")
    category = input("Category: ")
    in_stock = input("In stock? yes/no: ").lower() == "yes"

    perfume = {
        "name": name,
        "brand": brand,
        "price": price,
        "volume_ml": volume_ml,
        "notes": [note.strip() for note in notes],
        "category": category,
        "in_stock": in_stock
    }

    perfumes.insert_one(perfume)
    print("Perfume added successfully.")


def add_customer():
    print("\n--- Add Customer ---")
    full_name = input("Full name: ")
    email = input("Email: ")
    phone = input("Phone: ")
    member = input("Member? yes/no: ").lower() == "yes"
    city = input("City: ")

    customer = {
        "full_name": full_name,
        "email": email,
        "phone": phone,
        "member": member,
        "city": city
    }

    customers.insert_one(customer)
    print("Customer added successfully.")

def update_perfume():
    print("\n--- Update Perfume ---")
    perfume_id = input("Perfume ID: ")

    print("1. Update name")
    print("2. Update brand")
    print("3. Update price")
    print("4. Update volume")
    print("5. Update category")
    print("6. Update stock status")

    choice = input("Choose field to update: ")

    if choice == "1":
        new_value = input("New name: ")
        field = "name"
    elif choice == "2":
        new_value = input("New brand: ")
        field = "brand"
    elif choice == "3":
        new_value = float(input("New price: "))
        field = "price"
    elif choice == "4":
        new_value = int(input("New volume ml: "))
        field = "volume_ml"
    elif choice == "5":
        new_value = input("New category: ")
        field = "category"
    elif choice == "6":
        new_value = input("In stock? yes/no: ").lower() == "yes"
        field = "in_stock"
    else:
        print("Invalid option.")
        return

    perfumes.update_one(
        {"_id": ObjectId(perfume_id)},
        {"$set": {field: new_value}}
    )

    print("Perfume updated successfully.")


def delete_perfume():
    print("\n--- Delete Perfume ---")
    perfume_id = input("Perfume ID: ")

    perfumes.delete_one({"_id": ObjectId(perfume_id)})

    print("Perfume deleted successfully.")


def update_customer():
    print("\n--- Update Customer ---")
    customer_id = input("Customer ID: ")

    print("1. Update full name")
    print("2. Update email")
    print("3. Update phone")
    print("4. Update membership status")
    print("5. Update city")

    choice = input("Choose field to update: ")

    if choice == "1":
        new_value = input("New full name: ")
        field = "full_name"
    elif choice == "2":
        new_value = input("New email: ")
        field = "email"
    elif choice == "3":
        new_value = input("New phone: ")
        field = "phone"
    elif choice == "4":
        new_value = input("Member? yes/no: ").lower() == "yes"
        field = "member"
    elif choice == "5":
        new_value = input("New city: ")
        field = "city"
    else:
        print("Invalid option.")
        return

    customers.update_one(
        {"_id": ObjectId(customer_id)},
        {"$set": {field: new_value}}
    )

    print("Customer updated successfully.")


def delete_customer():
    print("\n--- Delete Customer ---")
    customer_id = input("Customer ID: ")

    customers.delete_one({"_id": ObjectId(customer_id)})

    print("Customer deleted successfully.")

def add_order():
    print("\n--- Add Order ---")

    customer_id = input("Customer ID: ")
    perfume_id = input("Perfume ID: ")

    quantity = int(input("Quantity: "))
    paid = input("Paid? yes/no: ").lower() == "yes"

    perfume = perfumes.find_one({
        "_id": ObjectId(perfume_id)
    })

    if perfume is None:
        print("Perfume not found.")
        return

    total_price = perfume["price"] * quantity

    order = {
        "customer_id": ObjectId(customer_id),
        "perfume_id": ObjectId(perfume_id),
        "quantity": quantity,
        "paid": paid,
        "total_price": total_price
    }

    orders.insert_one(order)

    print("Order added successfully.")


def menu():
    while True:
        print("\nFragrance Store Database")
        print("1. List perfumes")
        print("2. List customers")
        print("3. List orders")
        print("4. Add perfume")
        print("5. Add customer")  
        print("6. Update perfume price")
        print("7. Delete perfume")
        print("8. Update customer city")
        print("9. Delete customer")
        print("10. Add order")   
        print("0. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            list_perfumes()
        elif choice == "2":
            list_customers()
        elif choice == "3":
            list_orders()
        elif choice == "4":
            add_perfume()
        elif choice == "5":
            add_customer()
        elif choice == "6":
            update_perfume()
        elif choice == "7":
            delete_perfume()
        elif choice == "8":
            update_customer()
        elif choice == "9":
            delete_customer()
        elif choice == "10":
            add_order()
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Try again.")


menu()