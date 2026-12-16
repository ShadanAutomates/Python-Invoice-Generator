import os
import sys
from pathlib import Path

def get_customer_name():
    customer_name = input("Enter the customer's name: ")

    if customer_name.lower() == 'q':
        sys.exit("Program exited.")

    if not customer_name.replace(" ", "").isalpha():
        print("Please enter a valid name (letters only).")
        return get_customer_name()

    return customer_name.title()

def get_product_name():
    product_name = input('Enter the product name: ')
    if product_name.lower() == 'q':
         sys.exit("Program exited.")
    return product_name.title()

def get_product_amount():
    amount = input("Enter the product amount: ")

    if amount.lower() == 'q':
        sys.exit("Program exited.")

    try:
        return float(amount)
    except ValueError:
        print("Please enter a valid amount.")
        return get_product_amount()

while True:
 print('Press "q" at any time to exit the program.')
 customer_name = get_customer_name()
 product_name = get_product_name()
 product_amount = get_product_amount()

 invoice = f"""
 Welcome to the Invoice Generator!
 ---------------Invoice--------------------
    Customer Name: {customer_name}      
    Product Name: {product_name}        
    Product Amount: {product_amount}    
    Thank you for your purchase!       
 ------------------------------------------
 """
 print(invoice)

 file_name = f"{customer_name}_invoices.txt"
 print(f"Saving invoice to {file_name}...")

 # Create folder if it doesn't exist
 Invoices = Path('automated-invoice-generator/Invoices')
 Invoices.mkdir(parents=True, exist_ok=True)

 file_name = os.path.join("automated-invoice-generator/Invoices", f"{customer_name}_invoice.txt")

 print(os.getcwd())

 with open(file_name, "w") as file:
    file.write(invoice)

 print(f"Invoice saved to {file_name}")