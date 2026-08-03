"""
Gamerlaza - CAFETERIA Order Management System
Optimized Pizza Order Calculator with Item Tracking
"""

import sys
from collections import defaultdict

# ============================================================
# CONSTANTS & CONFIGURATION
# ============================================================

# Menu Data
MENU = {
    "p100": {"name": "Pizza Margherita", "price": 950},
    "p101": {"name": "Pizza Margherita CON PATATINE", "price": 1050},
    "p102": {"name": "Pizza Chicken", "price": 1200},
    "p103": {"name": "Pizza Sausage", "price": 1200},
    "p104": {"name": "Pizza Bacon HAM", "price": 1200},
    "p105": {"name": "Pizza MIX", "price": 1400},
    "p106": {"name": "Pizza Tonino Cipolla", "price": 1450},
    "p107": {"name": "Pizza More E MONTI", "price": 1250},
    "p108": {"name": "Pizza Sea food", "price": 1500},
    "p109": {"name": "Pizza Frutti DI Mare", "price": 1650},
    "p110": {"name": "Pizza VERDURA", "price": 1200},
    "p111": {"name": "Pizza salsicia", "price": 1600},
    "p112": {"name": "Pizza SALAMI", "price": 1600},
}

EXTRAS = {
    "e1": {"name": "EXTRA CHEESE", "price": 250},
    "e2": {"name": "CHIPS", "price": 350},
}

# ============================================================
# UI HELPERS
# ============================================================

def print_centered(text, width=100):
    """Print text centered within given width."""
    print(text.center(width))

def print_header():
    """Display store header."""
    print("\n")
    print_centered("Welcome!")
    print_centered("Gamerlaza - CAFETERIA")
    print("\n")
    print_centered("-" * 70)
    print("\n")

def print_footer():
    """Display order completion footer."""
    width = 100
    print("\n")
    print_centered("-" * 70, width)
    print_centered("Your order has been finalized. Order will be ready to pickup in 15 Mins", width)
    print_centered("Thank you for your purchase!", width)
    print_centered("HAVE A HAPPY MEAL :)", width)
    print("\n")
    print_centered("Programmed by Arosha Silva - 2024 A/L ICT", width)
    print("\n")

def display_menu():
    """Display the full menu with item numbers, names, and prices."""
    print("\n" + "=" * 110)
    print(" " * 45 + "MENU")
    print("=" * 110)
    print("\nAll the mentioned food items are available. Please use the Item numbers of each food to 'order'\n")
    print("-" * 110)
    print(f"{'Item Number':<15} {'Food Name':<40} {'Price':<10}")
    print("-" * 110)
    
    for item_id, details in MENU.items():
        print(f"{item_id:<15} {details['name']:<40} LKR: {details['price']:>8}")
    
    print("\n" + "=" * 50 + " EXTRAS " + "=" * 50 + "\n")
    print(f"{'Item Number':<15} {'Extra Item':<40} {'Price':<10}")
    print("-" * 110)
    for extra_id, details in EXTRAS.items():
        print(f"{extra_id:<15} {details['name']:<40} LKR: {details['price']:>8}")
    print("-" * 110 + "\n")

def get_valid_input(prompt, input_type=int, min_val=None, max_val=None, valid_options=None):
    """Get validated user input with error handling."""
    while True:
        try:
            user_input = input(prompt)
            if input_type == int:
                value = int(user_input)
                if min_val is not None and value < min_val:
                    print(f"Please enter a value >= {min_val}")
                    continue
                if max_val is not None and value > max_val:
                    print(f"Please enter a value <= {max_val}")
                    continue
                return value
            elif input_type == str and valid_options:
                value = user_input.strip().lower()
                if value not in valid_options:
                    print(f"Please enter one of: {', '.join(valid_options)}")
                    continue
                return value
            else:
                return user_input.strip()
        except ValueError:
            print("Invalid input. Please try again.")

# ============================================================
# CHEESE LOGIC FUNCTION
# ============================================================

def handle_extra_cheese(pizza_name, quantity, base_price):
    """
    Handle extra cheese selection with options:
    - Add cheese to all pizzas
    - Add cheese to specific number of pizzas
    - Skip cheese
    """
    print("-" * 70)
    extra_cheese = get_valid_input("Need extra cheese? (0/1): ", max_val=1)
    
    if extra_cheese == 0:
        print("Cheese add-on neglected")
        return base_price, 0
    
    # Ask if cheese should be added to all
    cheese_to_all = get_valid_input(f"Do you need cheese to all {quantity} pizza(s)? (0/1): ", max_val=1)
    
    if cheese_to_all == 1:
        # Add cheese to all pizzas
        cheese_cost = EXTRAS["e1"]["price"] * quantity
        total_price = base_price + cheese_cost
        print(f"Extra cheese will be added to all {quantity} of your {pizza_name}")
        print(f"Total with cheese = LKR: {total_price}")
        return total_price, quantity
    
    else:
        # Ask for specific number of pizzas to add cheese
        max_cheese = quantity
        cheese_quantity = get_valid_input(
            f"Confirm the number of {pizza_name} you need extra cheese (1-{max_cheese}): ", 
            min_val=1, 
            max_val=max_cheese
        )
        
        cheese_cost = EXTRAS["e1"]["price"] * cheese_quantity
        total_price = base_price + cheese_cost
        print(f"Extra cheese will be added to {cheese_quantity} of your {pizza_name}")
        print(f"Total with cheese = LKR: {total_price}")
        return total_price, cheese_quantity

# ============================================================
# CORE BUSINESS LOGIC
# ============================================================

def calculate_discount(total):
    """Calculate discount based on total amount."""
    if total < 10000:
        return 0, total
    elif 10000 <= total <= 15000:
        discount = total * 0.2  # 20%
        return discount, total - discount
    elif 15001 <= total <= 30000:
        discount = total * 0.125  # 12.5%
        return discount, total - discount
    elif 30001 <= total <= 40000:
        discount = total * 0.1  # 10%
        return discount, total - discount
    else:
        discount = total * 0.0833  # ~8.33%
        return discount, total - discount

def process_pizza_order(item_id, quantity):
    """Process a single pizza order with extras."""
    if item_id not in MENU:
        print(f"Error: {item_id} is not a valid item number.")
        return None
    
    pizza = MENU[item_id]
    print("-" * 70)
    print(f"Price of a {pizza['name']} is = LKR: {pizza['price']}")
    print("-" * 70)
    
    base_price = pizza['price'] * quantity
    print(f"Current Total is LKR: {base_price}")
    
    # Handle extra cheese with the new function
    total_price, cheese_count = handle_extra_cheese(pizza['name'], quantity, base_price)
    
    return {
        "item_id": item_id,
        "name": pizza['name'],
        "quantity": quantity,
        "total": total_price,
        "cheese_added": cheese_count > 0,
        "cheese_count": cheese_count
    }

def process_multiple_items():
    """Process multiple pizza items with quantities. Loop until user enters '0'."""
    cart_items = []
    item_count = {}
    total_items = 0
    total_quantity = 0
    
    print("\n" + "=" * 70)
    print("Enter items one by one. Type '0' when finished.")
    print("=" * 70 + "\n")
    
    while True:
        print("-" * 70)
        item_id = get_valid_input(
            "Enter Item Number : ", 
            input_type=str, 
            valid_options=list(MENU.keys()) + ['0']
        )
        
        if item_id == '0':
            if len(cart_items) == 0:
                print("\nNo items ordered. Please add at least one item.\n")
                continue
            break
        
        # Get quantity for this item
        quantity = get_valid_input(f"Quantity for {MENU[item_id]['name']} (1-10): ", max_val=10)
        
        # Process the order
        result = process_pizza_order(item_id, quantity)
        if result:
            cart_items.append(result)
            total_quantity += quantity
            total_items += 1
            
            # Track item counts
            item_count[item_id] = item_count.get(item_id, 0) + 1
            print(f"\n✓ {result['name']} added to the cart")
            print("-" * 70)
    
    return cart_items, item_count, total_items, total_quantity

# ============================================================
# PAYMENT PROCESSING
# ============================================================

def process_payment(total, items_count, total_quantity, item_count, cart_items):
    """Handle payment processing with order summary."""
    print("\n" + "=" * 70)
    print("ORDER SUMMARY")
    print("=" * 70)
    
    # Display item count and quantity
    print(f"\nTotal Main Items Purchased: {items_count}")
    print(f"Total Quantity of Items: {total_quantity}")
    
    print("\nItem Breakdown:")
    print("-" * 50)
    for item_id, count in item_count.items():
        if item_id in MENU:
            # Get cheese info for this item
            cheese_info = ""
            for item in cart_items:
                if item['item_id'] == item_id and item['cheese_count'] > 0:
                    cheese_info = f" (with extra cheese: {item['cheese_count']} pizza(s))"
                    break
            print(f"  {MENU[item_id]['name']}: {count} item(s){cheese_info}")
    
    print("\n" + "-" * 70)
    print(f"Subtotal: LKR: {total:.2f}")
    
    discount_amount, final_total = calculate_discount(total)
    
    if discount_amount > 0:
        print(f"Discount: LKR: {discount_amount:.2f}")
    print(f"Total Amount: LKR: {final_total:.2f}")
    print("-" * 70)
    
    print("\nPayment method")
    print(" cash / card ?")
    print("-" * 70)
    
    payment_method = get_valid_input("Type here: ", input_type=str, valid_options=['cash', 'card'])
    
    if payment_method == "cash":
        print("-" * 50 + " Payment Info " + "-" * 50)
        print(f"Order forwarded, Please pay LKR: {final_total:.2f} at the cashier")
        print("-" * 50 + " Payment Info " + "-" * 50)
        print_footer()
        return True
    else:
        if final_total <= 15000:
            print(f"Total = LKR: {final_total:.2f}")
            card_num = get_valid_input("Enter your card number: ", input_type=str)
            print("Payment is successful")
            print_footer()
            return True
        else:
            print(f"Payable amount LKR: {final_total:.2f} exceeds card limit")
            print("Please proceed to the cashier")
            print(f"Amount to be paid = LKR: {final_total:.2f}")
            print_footer()
            return True

# ============================================================
# MAIN PROGRAM
# ============================================================

def main():
    """Main program entry point."""
    # Display header and menu
    print_header()
    display_menu()
    
    # Process order - continuous loop until '0'
    cart_items, item_count, total_items, total_quantity = process_multiple_items()
    
    if not cart_items:
        print("No items were ordered. Exiting...")
        return
    
    # Calculate total
    total = sum(item['total'] for item in cart_items)
    print(f"\nYour Grand total - LKR: {total:.2f}")
    
    # Finalize order
    print("=" * 60)
    finalize = get_valid_input("FINALIZE YOUR ORDER? (0/1): ", max_val=1)
    
    if finalize == 1:
        process_payment(total, total_items, total_quantity, item_count, cart_items)
    else:
        print("Order was cancelled by the User")
        print_footer()

if __name__ == "__main__":
    main()