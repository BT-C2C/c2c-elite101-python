def begin_chatbot():

    print("Hello! I am you virutal helper for returns and exchanges.")

def start_return():
    print("\n--- RETURN PROCESS ---")
    print("Okay, let's help you return your item.")
    print("Choose the reason below:")
    print("A. Damaged or defective")
    print("B. Doesn't fit")
    print("C. Changed my mind / Not what I expected")
    print("D. Return to Main Menu")

    reason = input("Enter your reason (A-D): ").strip().upper()

    if reason in ['A', 'B', 'C']:
        print(f"\nGot it — you chose '{reason}'. Starting your return authorization...")
        print("Check your email — you'll get a pre-paid return label shortly.")
        print("Once we receive and inspect the item, we'll process your refund or store credit.")
    elif reason == 'D':
        return
    else:
        print("\nThat doesn't seem like a valid choice. Let's go back to the menu.")

def start_exchange():

    print("\n--- EXCHANGE PROCESS ---")
    print("We'll help you swap your item for a different size or color.")
    print("(You'll need your Order Number for this step.)")

    id_number = input("Enter your Order Number (e.g., ORD-12345): ").strip()

    if len(id_number) < 5:
        print("\nThat doesn't seem like a valid order number. Try again from the main menu.")
        return
    else:
        print(f"\nSearching for order '{id_number}'...")
        print("Order found")
        print("We'll guide you through picking a new size/color.")
        print("A new shipping label and replacement item will be sent soon.")

def show_policiy():

    print("\n--- RETURN & EXCHANGE POLICY ---")
    print(" Returns accepted within 30 days of delivery.")
    print(" Items must be unworn, unwashed, and have all original tags.")
    print(" Final Sale items are non-returnable/non-exchangeable.")
    print(" Exchanges are free; returns have a small $5 shipping fee.")
    print("\nFor the full policy, check our website.")

# Main program loop
while True:
    print("\n ---Main Menu---")
    print("1. Start a return")
    print("2. Start an exchange")
    print("3. View 'Return and Exchange Policy'")
    print("4. Exit")

    menu_choice = input("Please enter your choice (1-4): ").strip()
    if menu_choice == '1':
        start_return()
    elif menu_choice == '2':
        start_exchange()
    elif menu_choice == '3':
        show_policiy()
    elif menu_choice == '4':
        print("\nThank you for using the Clothes shopping virtual assitant")
        break
    else:
        print("\nTry typing a number between 1 and 4")
