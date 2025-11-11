# ========= Shoe Inventory Management =========

class Shoe:
    """Represent a shoe in inventory."""

    def __init__(self, country, code, product, cost, quantity):
        self.country = country
        self.code = code
        self.product = product
        self.cost = float(cost)
        self.quantity = int(quantity)

    def get_cost(self):
        """Return the shoe's cost."""
        return self.cost

    def get_quantity(self):
        """Return the shoe's quantity."""
        return self.quantity

    def __str__(self):
        """Return a string representation of the shoe."""
        return (
            f"{self.country}, {self.code}, {self.product}, "
            f"{self.cost}, {self.quantity}"
        )


shoe_list = []  # List to hold Shoe objects


def read_shoes_data():
    """Read inventory.txt and populate shoe_list with Shoe objects."""
    try:
        with open("inventory.txt", "r") as file:
            next(file)  # Skip header
            for line in file:
                line = line.strip()
                if line:
                    parts = line.split(",")
                    if len(parts) == 5:
                        country, code, product, cost, quantity = parts
                        shoe = Shoe(
                            country.strip(),
                            code.strip(),
                            product.strip(),
                            cost.strip(),
                            quantity.strip(),
                        )
                        shoe_list.append(shoe)
    except FileNotFoundError:
        print("Error: inventory.txt file not found.")
    except Exception as error:
        print(f"Error reading inventory file: {error}")


def capture_shoes():
    """Capture a new shoe from user input and add to inventory."""
    print("Enter shoe details:")
    country = input("Country: ").strip()
    code = input("Code: ").strip()
    product = input("Product: ").strip()

    while True:
        try:
            cost = float(input("Cost: ").strip())
            break
        except ValueError:
            print("Enter a valid number for cost.")

    while True:
        try:
            quantity = int(input("Quantity: ").strip())
            break
        except ValueError:
            print("Enter a valid whole number for quantity.")

    shoe = Shoe(country, code, product, cost, quantity)
    shoe_list.append(shoe)

    try:
        with open("inventory.txt", "a") as file:
            file.write(f"\n{country},{code},{product},{cost},{quantity}")
        print("Shoe added successfully.")
    except Exception as error:
        print(f"Failed to update inventory file: {error}")


def view_all():
    """Display all shoes in inventory."""
    if not shoe_list:
        print("No shoes in inventory.")
        return

    print(f"{'Country':<15}{'Code':<10}{'Product':<20}"
          f"{'Cost':<10}{'Quantity':<10}")
    print("-" * 65)
    for shoe in shoe_list:
        print(f"{shoe.country:<15}{shoe.code:<10}{shoe.product:<20}"
              f"{shoe.cost:<10}{shoe.quantity:<10}")


def re_stock():
    """Re-stock shoe with lowest quantity."""
    if not shoe_list:
        print("No shoes to re-stock.")
        return

    lowest_shoe = min(shoe_list, key=lambda s: s.quantity)
    print("Shoe with lowest quantity:")
    print(lowest_shoe)

    choice = input("Re-stock this item? (yes/no): ").strip().lower()
    if choice == "yes":
        while True:
            try:
                added_qty = int(input("Units to add: ").strip())
                if added_qty < 0:
                    print("Enter a positive number.")
                    continue
                break
            except ValueError:
                print("Enter a valid whole number.")

        lowest_shoe.quantity += added_qty
        print(f"Updated quantity for {lowest_shoe.product} is "
              f"{lowest_shoe.quantity}")

        try:
            with open("inventory.txt", "r") as file:
                lines = file.readlines()

            with open("inventory.txt", "w") as file:
                file.write(lines[0])  # Header
                for line in lines[1:]:
                    parts = line.strip().split(",")
                    if parts[1] == lowest_shoe.code:
                        file.write(
                            f"{lowest_shoe.country},{lowest_shoe.code},"
                            f"{lowest_shoe.product},{lowest_shoe.cost},"
                            f"{lowest_shoe.quantity}\n"
                        )
                    else:
                        file.write(line)
        except Exception as error:
            print(f"Failed to update inventory file: {error}")
    else:
        print("Re-stock cancelled.")


def search_shoe():
    """Search for a shoe by code and display details."""
    code = input("Enter shoe code: ").strip()
    for shoe in shoe_list:
        if shoe.code == code:
            print("Shoe found:")
            print(f"{'Country':<15}{'Code':<10}{'Product':<20}"
                  f"{'Cost':<10}{'Quantity':<10}")
            print(shoe)
            return shoe

    print("Shoe not found.")
    return None


def value_per_item():
    """Calculate and display total value for each shoe."""
    if not shoe_list:
        print("No shoes in inventory.")
        return

    print(f"{'Product':<20}{'Value':<10}")
    print("-" * 30)
    for shoe in shoe_list:
        value = shoe.get_cost() * shoe.get_quantity()
        print(f"{shoe.product:<20}{value:<10.2f}")


def highest_qty():
    """Display shoe with highest quantity for sale."""
    if not shoe_list:
        print("No shoes in inventory.")
        return

    highest_shoe = max(shoe_list, key=lambda s: s.quantity)
    print("Shoe with highest quantity - ON SALE!")
    print(highest_shoe)


def main_menu():
    """Display main menu and handle user selection."""
    read_shoes_data()

    while True:
        print("\n--- Shoe Inventory Menu ---")
        print("1. View all shoes")
        print("2. Capture a new shoe")
        print("3. Re-stock lowest quantity shoe")
        print("4. Search for a shoe by code")
        print("5. Calculate value per item")
        print("6. Display shoe with highest quantity (on sale)")
        print("7. Exit")

        choice = input("Select an option (1-7): ").strip()
        if choice == "1":
            view_all()
        elif choice == "2":
            capture_shoes()
        elif choice == "3":
            re_stock()
        elif choice == "4":
            search_shoe()
        elif choice == "5":
            value_per_item()
        elif choice == "6":
            highest_qty()
        elif choice == "7":
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid option, try again.")


if __name__ == "__main__":
    main_menu()