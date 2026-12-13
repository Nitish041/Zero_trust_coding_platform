def calculate_total(price, tax_rate, discount):
    subtotal = price - discount
    tax_amount = subtotal * tax_rate
    total = subtotal + tax_amount
    return total


def generate_invoice(customer_name, amount):
    message = f"Invoice for {customer_name}: {amount}"
    return message


base_price = 1200
tax = 0.18
discount_value = 100

final_total = calculate_total(base_price, tax, discount_value)
invoice_text = generate_invoice("Arjun", final_total)
print(invoice_text)
