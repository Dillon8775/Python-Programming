"""
ice_cream_cash_register_project.py: An application where you can buy different types of ice cream,
with different prices and flavors.
Created by: Dillon. S
10/8/26
"""

# Import tkinter module
import tkinter as tk
from tkinter import messagebox

class IceCream:
    """
    Holds an ice cream object, with different flavors and prices.
    """
    def __init__(self, flavor, price):
        self.__flavor = flavor
        self.__price = price

    def get_flavor(self):
        """
        :return: the flavor of ice cream
        """
        return self.__flavor

    def set_flavor(self, flavor):
        """
        :param flavor: the flavor of ice cream this object should have
        :return: None
        """
        self.__flavor = flavor

    def get_price(self):
        """
        :return: the price of ice cream
        """
        return self.__price

    def set_price(self, price):
        """
        :param price: the flavor of ice cream this object should have
        :return: None
        """
        self.__price = price

    def __str__(self):
        """
        :return: an Ice Cream object as a string
        """
        return f"{self.__flavor} - ${self.__price:.2f}"


class CashRegister:
    """
    Contains the user's shopping cart and a list of available ice creams that they can buy.
    """

    def __init__(self):
        """Initialize available ice creams and the shopping cart"""
        self.__available_ice_creams = [
            IceCream("Vanilla", 2.50),
            IceCream("Chocolate", 3.00),
            IceCream("Strawberry", 3.00),
            IceCream("Mint Chocolate Chip", 3.50),
            IceCream("Cookies and Cream", 3.50),
            IceCream("Cookie Dough", 4.00)
        ]

        self.__shopping_cart = []

    def get_available_ice_creams(self):
        """
        :return: the list of available ice creams
        """
        return self.__available_ice_creams

    def set_available_ice_creams(self, ice_creams):
        """
        :param ice_creams: the new list of available ice creams
        :return: None
        """
        self.__available_ice_creams = ice_creams

    def get_shopping_cart(self):
        """
        :return: the user's current shopping cart
        """
        return self.__shopping_cart

    def set_shopping_cart(self, shopping_cart):
        """
        :param shopping_cart: the new shopping cart
        :return: None
        """
        self.__shopping_cart = shopping_cart

    def add_ice_cream(self, ice_cream):
        """
        Adds an ice cream object to the shopping cart
        :return: None
        """
        self.__shopping_cart.append(ice_cream)

    def remove_ice_cream(self, ice_cream):
        """
        Removes an ice cream object from the shopping cart, if present
        :return: None
        """
        if ice_cream in self.__shopping_cart:
            self.__shopping_cart.remove(ice_cream)

    def get_cart_contents(self):
        """
        :return: all contents in the user's shopping cart
        """
        if len(self.__shopping_cart) == 0:
            # Return empty if nothing in cart (len is 0)
            return "Shopping cart is empty."

        # Initialize final result
        result = ""

        # Append each result to the list
        for ice_cream in self.__shopping_cart:
            result += str(ice_cream) + "\n"

        # Calculate the total
        total = self.get_total()

        # Add total to result
        result += f"\nTotal: ${total:.2f}"

        # Return result
        return result

    def get_total(self):
        """
        :return: the user's total for all items in their shopping cart
        """
        total = 0

        # Increment total for each ice cream's price
        for ice_cream in self.__shopping_cart:
            total += ice_cream.get_price()

        # Return the final total
        return total

# Create the CashRegister object
register = CashRegister()

# Define method to add item to cart based on current selection
def add_to_cart():
    selected = available_listbox.curselection()

    if not selected:
        messagebox.showwarning("No Selection", "Please select an ice cream.")
        return

    ice_cream = register.get_available_ice_creams()[selected[0]]

    register.add_ice_cream(ice_cream)

    update_cart()

# Define method to remove item from cart based on current selection
def remove_from_cart():
    selected = cart_listbox.curselection()

    if not selected:
        messagebox.showwarning("No Selection", "Please select an ice cream to remove.")
        return

    ice_cream = register.get_shopping_cart()[selected[0]]

    register.remove_ice_cream(ice_cream)

    update_cart()

# Define method to update the cart's total based on what the use has selected
def update_cart():
    cart_listbox.delete(0, tk.END)

    for ice_cream in register.get_shopping_cart():
        cart_listbox.insert(tk.END, str(ice_cream))

    total_label.config(
        text=f"Total: ${register.get_total():.2f}"
    )

# Define method to empty the user's cart
def empty_cart():
    register.set_shopping_cart([])

    update_cart()

# Define method to preview the user's order
def preview_order():
    customer_name = name_entry.get().strip()

    if customer_name == "":
        messagebox.showwarning("Missing Name", "Please enter your name.")
        return

    if len(register.get_shopping_cart()) == 0:
        messagebox.showwarning("Empty Cart", "Your shopping cart is empty.")
        return

    order = register.get_cart_contents()

    messagebox.showinfo(
        "Order Preview",
        f"Customer: {customer_name}\n\n{order}"
    )

# Define method to place a user's order
def place_order():
    customer_name = name_entry.get().strip()

    if customer_name == "":
        messagebox.showwarning("Missing Name", "Please enter your name.")
        return

    if len(register.get_shopping_cart()) == 0:
        messagebox.showwarning("Empty Cart", "Your shopping cart is empty.")
        return

    order = register.get_cart_contents()

    confirmed = messagebox.askyesno(
        "Confirm Order",
        f"Customer: {customer_name}\n\n"
        f"{order}\n\n"
        "Would you like to place this order?"
    )

    if confirmed:
        messagebox.showinfo(
            "Order Placed",
            f"Thank you, {customer_name}!\n\nYour order has been placed."
        )

        empty_cart()

# Create the main window using tkinter
window = tk.Tk()
window.title("Dillon's Ice Cream Truck")
window.geometry("750x600")

# Create the logo
logo_label = tk.Label(
    window, # apply it to window
    text="🍦\nICE CREAM TRUCK", # set text
    font=("Arial", 24, "bold") # with custom font
)

# Pack the logo
logo_label.pack(pady=10)

# Create a input frame for user's name and pack it
name_frame = tk.Frame(window)
name_frame.pack(pady=5)

# Create the label for the input, assign it to left
tk.Label(
    name_frame,
    text="Customer Name:"
).pack(side=tk.LEFT)

# Create an entry holding the user's name, and pack it
name_entry = tk.Entry(name_frame, width=30)
name_entry.pack(side=tk.LEFT, padx=5)

# Create the main frame
main_frame = tk.Frame(window)
main_frame.pack(pady=10)

# Create the list of available ice creams
available_frame = tk.Frame(main_frame)
available_frame.pack(side=tk.LEFT, padx=20)

# Create a label beside the list of available ice creams
tk.Label(
    available_frame,
    text="Available Ice Creams",
    font=("Arial", 14, "bold")
).pack()

# Create the list box
available_listbox = tk.Listbox(
    available_frame,
    width=30,
    height=12
)

# Pack the list box
available_listbox.pack()

# Add each available ice cream to the list from CashRegister
for ice_cream in register.get_available_ice_creams():
    available_listbox.insert(tk.END, str(ice_cream))

# Add the "Add to Cart" button, to add an ice cream object to the cart
add_button = tk.Button(
    available_frame,
    text="Add to Cart",
    command=add_to_cart
)

# Pack the button
add_button.pack(pady=5)

# Create the shopping cart frame
cart_frame = tk.Frame(main_frame)
cart_frame.pack(side=tk.LEFT, padx=20)

# With the label
tk.Label(
    cart_frame,
    text="Shopping Cart",
    font=("Arial", 14, "bold")
).pack()

# And list box of bought ice creams
cart_listbox = tk.Listbox(
    cart_frame,
    width=30,
    height=12
)

# Pack list box
cart_listbox.pack()

# Add "Remove Selected" button to remove the user's current selection of Ice cream
remove_button = tk.Button(
    cart_frame,
    text="Remove Selected",
    command=remove_from_cart
)

# Pack the button
remove_button.pack(pady=5)

# Create the total label
total_label = tk.Label(
    window,
    text="Total: $0.00",
    font=("Arial", 16, "bold")
)

# Pack it
total_label.pack(pady=10)

# Create final buttons frame
button_frame = tk.Frame(window)
button_frame.pack(pady=10)

# Button to preview user order
preview_button = tk.Button(
    button_frame,
    text="Preview Order",
    command=preview_order,
    width=15
)

# Pack it to left side
preview_button.pack(side=tk.LEFT, padx=5)

# Empty cart button
empty_button = tk.Button(
    button_frame,
    text="Empty Cart",
    command=empty_cart,
    width=15
)

# Pack it to middle
empty_button.pack(side=tk.LEFT, padx=5)

# Place order button
order_button = tk.Button(
    button_frame,
    text="Place Order",
    command=place_order,
    width=15
)

# Pack it to right side
order_button.pack(side=tk.LEFT, padx=5)

# Tick the window
window.mainloop()