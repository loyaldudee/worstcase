import sys
from utils.validator import positive_integer
from services.customer_service import (
    add_customer, get_all_customers, update_customer, delete_customer
)
from services.membership_service import (
    add_membership_plan, get_all_membership_plans, apply_seasonal_discount
)
from services.account_service import (
    create_membership_account, renew_membership, expire_membership,
    get_all_accounts, delete_membership_account, get_account
)

def display_menu():
    print("\n" + "=" * 10 + " FreshBasket Store " + "=" * 10)
    print("1. Register Customer")
    print("2. Add Membership Plan")
    print("3. View Memberships")
    print("4. Create Membership Account")
    print("5. Renew Membership")
    print("6. Expire Membership")
    print("7. View Accounts")
    print("8. Exit")

def run_store_system():
    while True:
        display_menu()
        choice = input("Enter your choice (1-8): ").strip()
        
        if choice == "1":
            print("\n--- Register Customer ---")
            cust_id = input("Enter Customer ID (e.g. CUS04): ").strip()
            if not cust_id:
                print("Error: Customer ID cannot be empty.")
                continue
            name = input("Enter Name: ").strip()
            age_str = input("Enter Age: ").strip()
            if not positive_integer(age_str):
                print("Error: Age must be a positive integer.")
                continue
            age = int(age_str)
            phone = input("Enter Phone: ").strip()
            email = input("Enter Email: ").strip()
            wallet_str = input("Enter Initial Wallet Balance: ").strip()
            try:
                wallet = float(wallet_str)
                if wallet < 0:
                    raise ValueError
            except ValueError:
                print("Error: Wallet balance must be a non-negative number.")
                continue

            success = add_customer(cust_id, name, age, phone, email, wallet)
            if success:
                print(f"Customer {name} registered successfully!")
            else:
                print("Error: Customer ID already exists.")

        elif choice == "2":
            print("\n--- Add Membership Plan ---")
            plan_id = input("Enter Plan ID (e.g. SIL-102): ").strip()
            if not plan_id:
                print("Error: Plan ID cannot be empty.")
                continue
            plan_type = input("Enter Plan Type (Silver/Gold/Premium): ").strip()
            if plan_type.lower() not in ["silver", "gold", "premium"]:
                print("Error: Invalid plan type. Must be Silver, Gold, or Premium.")
                continue
            fee_str = input("Enter Monthly Fee: ").strip()
            try:
                monthly_fee = float(fee_str)
                if monthly_fee < 0:
                    raise ValueError
            except ValueError:
                print("Error: Monthly fee must be a non-negative number.")
                continue
            discount_str = input("Enter Discount Percentage: ").strip()
            try:
                discount_percentage = float(discount_str)
                if not (0 <= discount_percentage <= 100):
                    raise ValueError
            except ValueError:
                print("Error: Discount percentage must be between 0 and 100.")
                continue

            try:
                success = add_membership_plan(plan_id, plan_type, monthly_fee, discount_percentage)
                if success:
                    print(f"{plan_type.capitalize()} plan {plan_id} added successfully!")
                else:
                    print("Error: Plan ID already exists.")
            except Exception as e:
                print(f"Error adding plan: {e}")

        elif choice == "3":
            print("\n--- View Memberships ---")
            plans = get_all_membership_plans()
            if not plans:
                print("No membership plans available.")
            else:
                for plan in plans:
                    festival_disc = getattr(plan, "festival_discount", 0.0)
                    disc_str = f" | Festival Discount: {festival_disc}%" if festival_disc > 0 else ""
                    print(f"{plan}{disc_str}")
                
                # Interactive Seasonal Discount option
                apply_disc = input("\nDo you want to apply a festival discount to a plan? (y/n): ").strip().lower()
                if apply_disc == 'y':
                    p_id = input("Enter Plan ID: ").strip()
                    disc_val_str = input("Enter Festival Discount %: ").strip()
                    try:
                        disc_val = float(disc_val_str)
                        if not (0 <= disc_val <= 100):
                            raise ValueError
                    except ValueError:
                        print("Error: Invalid discount value.")
                        continue
                    
                    if apply_seasonal_discount(p_id, disc_val):
                        print(f"Successfully applied {disc_val}% festival discount to plan {p_id}!")
                    else:
                        print("Error: Plan not found.")

        elif choice == "4":
            print("\n--- Create Membership Account ---")
            cust_id = input("Enter Customer ID: ").strip()
            plan_id = input("Enter Membership Plan ID: ").strip()
            months_str = input("Enter Number of Months: ").strip()
            if not positive_integer(months_str):
                print("Error: Months must be a positive integer.")
                continue
            months = int(months_str)

            success, result = create_membership_account(cust_id, plan_id, months)
            if success:
                print(f"Success! {result}")
            else:
                print(f"Failed to create account: {result}")

        elif choice == "5":
            print("\n--- Renew Membership ---")
            acc_id = input("Enter Account ID: ").strip()
            months_str = input("Enter Number of Months: ").strip()
            if not positive_integer(months_str):
                print("Error: Months must be a positive integer.")
                continue
            months = int(months_str)

            account = get_account(acc_id)
            if not account:
                print("Error: Account not found.")
                continue

            # Check if user wants to apply a renewal offer first (illustrates dynamic attribute setattr)
            apply_offer = input("Do you want to apply a renewal offer discount % to this account? (y/n): ").strip().lower()
            if apply_offer == 'y':
                offer_str = input("Enter Renewal Offer Discount %: ").strip()
                try:
                    offer_val = float(offer_str)
                    if not (0 <= offer_val <= 100):
                        raise ValueError
                    setattr(account, "renewal_offer", offer_val)
                    print(f"Applied renewal offer discount of {offer_val}% to account {acc_id}.")
                except ValueError:
                    print("Error: Invalid discount percentage.")
                    continue

            success, msg = renew_membership(acc_id, months)
            print(msg)

        elif choice == "6":
            print("\n--- Expire Membership ---")
            acc_id = input("Enter Account ID: ").strip()
            if expire_membership(acc_id):
                print(f"Account {acc_id} has been expired.")
            else:
                print("Error: Account not found.")

        elif choice == "7":
            print("\n--- View Accounts ---")
            accounts = get_all_accounts()
            if not accounts:
                print("No membership accounts found.")
            else:
                for acc in accounts:
                    offer_disc = getattr(acc, "renewal_offer", 0.0)
                    offer_str = f" | Renewal Offer: {offer_disc}%" if offer_disc > 0 else ""
                    print(f"{acc}{offer_str}")

        elif choice == "8":
            print("Exiting store system. Goodbye!")
            sys.exit(0)
            
        else:
            print("Invalid option. Please choose between 1 and 8.")
