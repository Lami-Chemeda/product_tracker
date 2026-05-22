products = []

while True:

    print("\n===== Product Tracker =====")
    print("1. Add Product")
    print("2. List Products")
    print("3. Delete Product")
    print("4. Exit")

    choice = input("Choose option: ")

    if choice == "1":

        product = input("Enter product name: ")
        products.append(product)

        print("Product added successfully.")

    elif choice == "2":

        print("\nProduct List:")

        for p in products:
            print("-", p)

    elif choice == "3":

        product = input("Enter product to delete: ")

        if product in products:
            products.remove(product)
            print("Product deleted.")

        else:
            print("Product not found.")

    elif choice == "4":

        print("Exiting program...")
        break

    else:
        print("Invalid choice.")
