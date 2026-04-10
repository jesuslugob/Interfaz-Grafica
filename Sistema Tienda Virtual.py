# REQUIREMENT:
# Install customtkinter before running:
# pip install customtkinter

import customtkinter as ctk
from tkinter import messagebox

# =========================
# UI CONFIGURATION
# =========================
ctk.set_appearance_mode("dark")  # Dark mode
ctk.set_default_color_theme("blue")  # Theme color


# =========================
# PRODUCT MODEL CLASS
# =========================
class Product:
    def __init__(self, name, price, stock, quantity=1, category="General"):
        # Basic attributes
        self.name = name
        self.price = price
        self.stock = stock
        self.quantity = quantity
        self.category = category
        self.discount = 0  # Percentage

    # Apply discount to the product
    def apply_discount(self, percentage=0):
        self.discount = percentage

    # Calculate final price after discount
    def calculate_final_price(self):
        return self.quantity * self.price * (1 - self.discount / 100)

    # Sell product (reduce stock)
    def sell(self):
        if self.quantity <= self.stock:
            self.stock -= self.quantity
            return True
        return False


# =========================
# MAIN APPLICATION CLASS
# =========================
class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Window settings
        self.title("🛒 Virtual Store PRO")
        self.geometry("1000x700")

        # Store products list
        self.products = []

        # =========================
        # SIDEBAR (LEFT PANEL)
        # =========================
        sidebar = ctk.CTkFrame(self, width=200)
        sidebar.pack(side="left", fill="y")

        ctk.CTkLabel(sidebar, text="Dashboard", font=("Segoe UI", 18, "bold")).pack(pady=15)

        # Buttons for invoice and inventory
        ctk.CTkButton(sidebar, text="Invoice", command=self.show_invoice).pack(pady=10, fill="x", padx=10)
        ctk.CTkButton(sidebar, text="Inventory", command=self.show_inventory).pack(pady=10, fill="x", padx=10)

        # =========================
        # MAIN PANEL (RIGHT)
        # =========================
        main = ctk.CTkFrame(self)
        main.pack(side="right", expand=True, fill="both", padx=10, pady=10)

        # Input fields
        self.name_entry = ctk.CTkEntry(main, placeholder_text="Product Name")
        self.name_entry.pack(pady=5)

        self.price_entry = ctk.CTkEntry(main, placeholder_text="Price")
        self.price_entry.pack(pady=5)

        self.stock_entry = ctk.CTkEntry(main, placeholder_text="Stock")
        self.stock_entry.pack(pady=5)

        self.quantity_entry = ctk.CTkEntry(main, placeholder_text="Quantity to buy")
        self.quantity_entry.pack(pady=5)

        # Product category selector
        self.category_box = ctk.CTkComboBox(
            main, values=["Food", "Electronics", "Clothing"]
        )
        self.category_box.pack(pady=5)

        # Discount input
        self.discount_entry = ctk.CTkEntry(main, placeholder_text="Discount (%)")
        self.discount_entry.pack(pady=5)

        # =========================
        # BUTTONS
        # =========================
        buttons_frame = ctk.CTkFrame(main)
        buttons_frame.pack(pady=10)

        ctk.CTkButton(buttons_frame, text="Add", command=self.add_product).grid(row=0, column=0, padx=5)
        ctk.CTkButton(buttons_frame, text="Delete", command=self.delete_product).grid(row=0, column=1, padx=5)
        ctk.CTkButton(buttons_frame, text="Sell", command=self.sell_product).grid(row=0, column=2, padx=5)
        ctk.CTkButton(buttons_frame, text="Apply Discount", command=self.apply_discount).grid(row=0, column=3, padx=5)

        # Product display area
        self.textbox = ctk.CTkTextbox(main, width=750, height=300)
        self.textbox.pack(pady=10)

    # =========================
    # UPDATE PRODUCT LIST DISPLAY
    # =========================
    def update_display(self):
        self.textbox.delete("1.0", "end")
        for i, p in enumerate(self.products):
            self.textbox.insert(
                "end",
                f"{i+1}. [{p.category}] {p.name} | Stock: {p.stock} | "
                f"Qty: {p.quantity} | Price: ${p.price} | Discount: {p.discount}%\n"
            )

    # =========================
    # ADD PRODUCT
    # =========================
    def add_product(self):
        try:
            product = Product(
                self.name_entry.get(),
                float(self.price_entry.get()),
                int(self.stock_entry.get()),
                int(self.quantity_entry.get()),
                self.category_box.get()
            )
            self.products.append(product)
            self.update_display()
        except:
            messagebox.showerror("Error", "Invalid data")

    # =========================
    # DELETE LAST PRODUCT
    # =========================
    def delete_product(self):
        if self.products:
            self.products.pop()
            self.update_display()

    # =========================
    # SELL PRODUCT (REDUCE STOCK)
    # =========================
    def sell_product(self):
        if not self.products:
            return

        product = self.products[-1]

        if product.sell():
            messagebox.showinfo("Success", "Sale completed")
        else:
            messagebox.showerror("Error", "Not enough stock")

        self.update_display()

    # =========================
    # APPLY DISCOUNT
    # =========================
    def apply_discount(self):
        try:
            discount = float(self.discount_entry.get())
            if not self.products:
                return

            product = self.products[-1]
            product.apply_discount(discount)
            self.update_display()

        except:
            messagebox.showerror("Error", "Invalid discount")

    # =========================
    # MODERN INVOICE WINDOW
    # =========================
    def show_invoice(self):
        window = ctk.CTkToplevel(self)
        window.title("Invoice")
        window.geometry("600x500")

        # Title
        ctk.CTkLabel(
            window, text="🧾 INVOICE",
            font=("Segoe UI", 20, "bold"),
            text_color="#00e5ff"
        ).pack(pady=10)

        # Scrollable frame
        frame = ctk.CTkScrollableFrame(window, width=550, height=300)
        frame.pack(pady=10)

        total = 0

        # Show all products
        for p in self.products:
            subtotal = p.calculate_final_price()

            text = (
                f"[{p.category}] {p.name} | Qty: {p.quantity} | "
                f"Price: ${p.price} | Discount: {p.discount}% | "
                f"Subtotal: ${subtotal:.2f}"
            )

            ctk.CTkLabel(frame, text=text, anchor="w").pack(fill="x", padx=10, pady=2)
            total += subtotal

        # Total
        ctk.CTkLabel(
            window,
            text=f"TOTAL: ${total:.2f}",
            font=("Segoe UI", 18, "bold"),
            text_color="#00e5ff"
        ).pack(pady=10)

    # =========================
    # INVENTORY WINDOW
    # =========================
    def show_inventory(self):
        window = ctk.CTkToplevel(self)
        window.title("Inventory")
        window.geometry("500x400")

        ctk.CTkLabel(
            window, text="📦 INVENTORY",
            font=("Segoe UI", 18, "bold"),
            text_color="#00e5ff"
        ).pack(pady=10)

        frame = ctk.CTkScrollableFrame(window, width=450, height=250)
        frame.pack(pady=10)

        for p in self.products:
            text = f"[{p.category}] {p.name} → Stock: {p.stock}"
            ctk.CTkLabel(frame, text=text, anchor="w").pack(fill="x", padx=10, pady=3)


# =========================
# RUN APPLICATION
# =========================
if __name__ == "__main__":
    app = App()
    app.mainloop()