def calculate_discount(price, discount_percent):
    """
    Calculate the final price after applying a discount.
    
    Args:
        price (float): The original price of the item
        discount_percent (float): The discount percentage (0-100)
    
    Returns:
        float: The final price after discount, or original price if discount < 20%
    """
    if discount_percent >= 20:
        # Apply the discount
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price
    else:
        # No discount applied, return original price
        return price


def main():
    """Main function to handle user input and display results."""
    print("=== Discount Calculator ===")
    print()
    
    try:
        # Get user input for price
        price = float(input("Enter the original price of the item: $"))
        
        # Get user input for discount percentage
        discount_percent = float(input("Enter the discount percentage (0-100): "))
        
        # Validate inputs
        if price < 0:
            print("Error: Price cannot be negative.")
            return
        
        if discount_percent < 0 or discount_percent > 100:
            print("Error: Discount percentage must be between 0 and 100.")
            return
        
        # Calculate the final price
        final_price = calculate_discount(price, discount_percent)
        
        # Display results
        print()
        print("=== Results ===")
        print(f"Original Price: ${price:.2f}")
        print(f"Discount Percentage: {discount_percent}%")
        
        if discount_percent >= 20:
            discount_amount = price * (discount_percent / 100)
            print(f"Discount Amount: ${discount_amount:.2f}")
            print(f"Final Price: ${final_price:.2f}")
        else:
            print("No discount applied (discount must be 20% or higher)")
            print(f"Final Price: ${final_price:.2f}")
            
    except ValueError:
        print("Error: Please enter valid numbers for price and discount percentage.")
    except KeyboardInterrupt:
        print("\n\nProgram interrupted by user.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()
