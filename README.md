# Week 3 Assignment - Discount Calculator

## Description

A Python program that calculates discounts on items. The program includes:
- A function `calculate_discount(price, discount_percent)` that applies discounts only when they are 20% or higher
- User input prompts for price and discount percentage
- Clear output showing the final price

## How to Run

```bash
python3 discount_calculator.py
```

## Function Details

- **`calculate_discount(price, discount_percent)`**
  - Takes original price and discount percentage as parameters
  - Returns discounted price if discount ≥ 20%, otherwise returns original price
  - Formula: `final_price = price - (price × discount_percent / 100)`

## Example Usage

```
Enter the original price of the item: $100
Enter the discount percentage (0-100): 25

Original Price: $100.00
Discount Percentage: 25%
Discount Amount: $25.00
Final Price: $75.00
```

## Requirements

- Python 3.6+
- No external dependencies
