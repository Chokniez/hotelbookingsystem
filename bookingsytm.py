# =============================================
#        HOTEL BOOKING SYSTEM (Modular)
# =============================================

# === CONSTANT VALUES ===
room_rate = [800, 2000, 3500]  # 1=Standard, 2=Family, 3=Executive
child_rate = 100
adult_rate = 300

# === DATA STORAGE (Lists) ===
booking_names = []
room_types = []
days_list = []
child_list = []
adult_list = []
discounts = []
totals = []


# === DISPLAY FUNCTIONS ===
def show_menu():
    """Displays the main menu options."""
    print("\n===== HOTEL BOOKING SYSTEM =====")
    print("[1] Book a Room")
    print("[2] View All Bookings")
    print("[3] Remove a Booking")
    print("[4] Clear All Bookings")
    print("[5] Exit")


def show_room_options():
    """Displays available room types and prices."""
    print("\nRoom Types:")
    print("1. Standard - Php 800/day")
    print("2. Family - Php 2000/day")
    print("3. Executive - Php 3500/day")


# === BOOKING FUNCTIONS ===
def book_room():
    """Handles the process of booking a room."""
    try:
        # Step 1: Ask for booking name first
        booking_name = input("Enter booking name: ").strip()
        if booking_name == "":
            print("Booking name cannot be empty!")
            return

        # Step 2: Then show room options
        show_room_options()

        # Step 3: Collect booking details
        room = int(input("Choose room (1-3): "))
        days = int(input("Days to stay: "))
        children = int(input("Extra children: "))
        adults = int(input("Extra adults: "))

        # Validate room choice
        if room not in [1, 2, 3]:
            print("Invalid room type!")
            return

        # Step 4: Calculate total cost
        base = room_rate[room - 1] * days
        add_child = children * child_rate * days
        add_adult = adults * adult_rate * days
        subtotal = base + add_child + add_adult

        # Step 5: Handle discount
        discount = int(input("Discount (10/15/20): "))
        if discount not in [10, 15, 20]:
            discount = 0

        total = subtotal - (subtotal * discount / 100)

        # Step 6: Store booking data
        booking_names.append(booking_name)
        room_types.append(["Standard", "Family", "Executive"][room - 1])
        days_list.append(days)
        child_list.append(children)
        adult_list.append(adults)
        discounts.append(discount)
        totals.append(total)

        # Step 7: Show invoice
        show_invoice(booking_name, room_types[-1], days, children, adults, subtotal, discount, total)

    except ValueError:
        print("Invalid input! Please enter numeric values.")


def show_invoice(name, room_type, days, children, adults, subtotal, discount, total):
    """Displays an invoice for a single booking."""
    print("\n--- BOOKING INVOICE ---")
    print(f"Booking Name: {name}")
    print(f"Room Type: {room_type}")
    print(f"Days Stayed: {days}")
    print(f"Extra Children: {children}")
    print(f"Extra Adults: {adults}")
    print(f"Subtotal: Php {subtotal:.2f}")
    print(f"Discount: {discount}%")
    print(f"Total: Php {total:.2f}")


def view_bookings():
    """Displays all existing bookings."""
    if len(booking_names) == 0:
        print("\nNo bookings yet.")
        return

    print("\n=== ALL BOOKINGS ===")
    for i in range(len(booking_names)):
        print(f"\nBooking {i + 1}:")
        print(f"Booking Name: {booking_names[i]}")
        print(f"Room Type: {room_types[i]}")
        print(f"Days Stayed: {days_list[i]}")
        print(f"Extra Children: {child_list[i]}")
        print(f"Extra Adults: {adult_list[i]}")
        print(f"Discount: {discounts[i]}%")
        print(f"Total: Php {totals[i]:.2f}")


def remove_booking():
    """Removes a booking by number."""
    if len(booking_names) == 0:
        print("\nNo bookings to remove.")
        return

    view_bookings()
    try:
        index = int(input("\nEnter booking number to remove: ")) - 1
        if 0 <= index < len(booking_names):
            confirm = input(f"Are you sure you want to remove booking '{booking_names[index]}'? (y/n): ").lower()
            if confirm == "y":
                del booking_names[index]
                del room_types[index]
                del days_list[index]
                del child_list[index]
                del adult_list[index]
                del discounts[index]
                del totals[index]
                print("Booking removed successfully.")
            else:
                print("Removal cancelled.")
        else:
            print("Invalid booking number.")
    except ValueError:
        print("Please enter a valid number.")


def clear_all_bookings():
    """Clears all booking records with confirmation."""
    if len(booking_names) == 0:
        print("\nNo bookings to clear.")
        return

    confirm = input("\nAre you sure you want to clear all bookings? (y/n): ").lower()
    if confirm == "y":
        booking_names.clear()
        room_types.clear()
        days_list.clear()
        child_list.clear()
        adult_list.clear()
        discounts.clear()
        totals.clear()
        print("All bookings cleared.")
    else:
        print("Action cancelled.")


# === MAIN PROGRAM LOOP ===
def main():
    """Main control loop."""
    while True:
        show_menu()
        choice = input("Enter choice: ")

        if choice == "1":
            book_room()
        elif choice == "2":
            view_bookings()
        elif choice == "3":
            remove_booking()
        elif choice == "4":
            clear_all_bookings()
        elif choice == "5":
            print("\nThank you for using the system!")
            break
        else:
            print("Invalid choice. Try again!")


# === PROGRAM START ===
if __name__ == "__main__":
    main()
