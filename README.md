# Week 3 Assignment - Discount Calculator

## Description

This program implements a discount calculation system that:
1. Defines a function `calculate_discount(price, discount_percent)` that calculates the final price after applying a discount
2. Prompts the user to enter the original price and discount percentage
3. Applies the discount only if it's 20% or higher, otherwise returns the original price
4. Displays the results in a user-friendly format

## Requirements

- Python 3.6 or higher
- No external dependencies required

## How to Run

1. Navigate to the project directory
2. Run the program:
   ```bash
   python discount_calculator.py
   ```

## Program Features

### Core Function
- `calculate_discount(price, discount_percent)`: Calculates final price after discount
  - **Parameters:**
    - `price`: Original price of the item (float)
    - `discount_percent`: Discount percentage (0-100, float)
  - **Returns:** Final price after discount, or original price if discount < 20%

### Business Logic
- **Discount Threshold:** Only applies discount when percentage is 20% or higher
- **Calculation:** `final_price = original_price - (original_price × discount_percentage / 100)`
- **Edge Cases:** Returns original price for discounts below 20%

### User Experience
- Clear prompts for price and discount percentage
- Input validation (non-negative price, valid percentage range)
- Detailed results display including:
  - Original price
  - Discount percentage
  - Discount amount (if applicable)
  - Final price
- Error handling for invalid inputs
- Graceful program termination

## Example Usage

### Example 1: 25% Discount (Applied)
```
=== Discount Calculator ===

Enter the original price of the item: $100
Enter the discount percentage (0-100): 25

=== Results ===
Original Price: $100.00
Discount Percentage: 25%
Discount Amount: $25.00
Final Price: $75.00
```

### Example 2: 15% Discount (Not Applied)
```
=== Discount Calculator ===

Enter the original price of the item: $100
Enter the discount percentage (0-100): 15

=== Results ===
Original Price: $100.00
Discount Percentage: 15%
No discount applied (discount must be 20% or higher)
Final Price: $100.00
```

### Example 3: 0% Discount
```
=== Discount Calculator ===

Enter the original price of the item: $50
Enter the discount percentage (0-100): 0

=== Results ===
Original Price: $50.00
Discount Percentage: 0%
No discount applied (discount must be 20% or higher)
Final Price: $50.00
```

## Error Handling

The program handles various error scenarios:
- **Invalid Numbers:** Non-numeric inputs for price or discount
- **Negative Values:** Negative prices are rejected
- **Invalid Percentages:** Discount percentages outside 0-100 range
- **User Interruption:** Graceful handling of Ctrl+C
- **Unexpected Errors:** Generic error catching and display

## Code Structure

```
discount_calculator.py
├── calculate_discount()    # Core discount calculation logic
├── main()                 # User interaction and program flow
└── __main__ block        # Program entry point
```

## Testing the Function

You can also test the `calculate_discount` function directly in Python:

```python
from discount_calculator import calculate_discount

# Test cases
print(calculate_discount(100, 25))  # Should return 75.0
print(calculate_discount(100, 15))  # Should return 100.0
print(calculate_discount(50, 0))    # Should return 50.0
print(calculate_discount(200, 50))  # Should return 100.0
```
