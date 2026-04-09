# REQUIERE: pip install customtkinter
import customtkinter as ctk
from tkinter import messagebox

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# =========================
# MODELO
# =========================
class Producto:
    def __init__(self, nombre, precio, stock, cantidad=1, tipo="General"):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock
        self.cantidad = cantidad
        self.tipo = tipo
        self.descuento = 0

    def calcular_descuento(self, porcentaje=0):
        self.descuento = porcentaje

    def calcular_precio_final(self):
        return self.cantidad * self.precio * (1 - self.descuento / 100)

    def vender(self):
        if self.cantidad <= self.stock:
            self.stock -= self.cantidad
            return True
        return False

# =========================
# APP
# =========================
class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("🛒 Tienda Virtual PRO")
        self.geometry("1000x700")

        self.productos = []

        # SIDEBAR
        sidebar = ctk.CTkFrame(self, width=200)
        sidebar.pack(side="left", fill="y")

        ctk.CTkLabel(sidebar, text="Panel", font=("Segoe UI", 18, "bold")).pack(pady=15)
        ctk.CTkButton(sidebar, text="Factura", command=self.factura).pack(pady=10, fill="x", padx=10)
        ctk.CTkButton(sidebar, text="Inventario", command=self.ver_stock).pack(pady=10, fill="x", padx=10)

        # MAIN
        main = ctk.CTkFrame(self)
        main.pack(side="right", expand=True, fill="both", padx=10, pady=10)

        self.nombre = ctk.CTkEntry(main, placeholder_text="Nombre")
        self.nombre.pack(pady=5)

        self.precio = ctk.CTkEntry(main, placeholder_text="Precio")
        self.precio.pack(pady=5)

        self.stock = ctk.CTkEntry(main, placeholder_text="Stock")
        self.stock.pack(pady=5)

        self.cantidad = ctk.CTkEntry(main, placeholder_text="Cantidad")
        self.cantidad.pack(pady=5)

        self.tipo = ctk.CTkComboBox(main, values=["Alimento", "Electronico", "Ropa"])
        self.tipo.pack(pady=5)

        self.descuento_input = ctk.CTkEntry(main, placeholder_text="Descuento (%)")
        self.descuento_input.pack(pady=5)

        btns = ctk.CTkFrame(main)
        btns.pack(pady=10)

        ctk.CTkButton(btns, text="Agregar", command=self.agregar).grid(row=0, column=0, padx=5)
        ctk.CTkButton(btns, text="Eliminar", command=self.eliminar).grid(row=0, column=1, padx=5)
        ctk.CTkButton(btns, text="Vender", command=self.vender).grid(row=0, column=2, padx=5)
        ctk.CTkButton(btns, text="Descuento", command=self.aplicar_descuento).grid(row=0, column=3, padx=5)

        self.lista = ctk.CTkTextbox(main, width=750, height=300)
        self.lista.pack(pady=10)

    def actualizar(self):
        self.lista.delete("1.0", "end")
        for i, p in enumerate(self.productos):
            self.lista.insert(
                "end",
                f"{i+1}. [{p.tipo}] {p.nombre} | Stock: {p.stock} | Cant: {p.cantidad} | Precio: ${p.precio} | Desc: {p.descuento}%\n"
            )

    def agregar(self):
        try:
            p = Producto(
                self.nombre.get(),
                float(self.precio.get()),
                int(self.stock.get()),
                int(self.cantidad.get()),
                self.tipo.get()
            )
            self.productos.append(p)
            self.actualizar()
        except:
            messagebox.showerror("Error","Datos inválidos")

    def eliminar(self):
        if self.productos:
            self.productos.pop()
            self.actualizar()

    def vender(self):
        if not self.productos:
            return
        p = self.productos[-1]
        if p.vender():
            messagebox.showinfo("Venta","Realizada")
        else:
            messagebox.showerror("Error","Sin stock")
        self.actualizar()

    def aplicar_descuento(self):
        try:
            porcentaje = float(self.descuento_input.get())
            if not self.productos:
                return
            p = self.productos[-1]
            p.calcular_descuento(porcentaje)
            self.actualizar()
        except:
            messagebox.showerror("Error","Ingrese un descuento válido")

    # 🔥 FACTURA MODERNA
    def factura(self):
        win = ctk.CTkToplevel(self)
        win.title("Factura Moderna")
        win.geometry("600x500")

        ctk.CTkLabel(win, text="🧾 FACTURA", font=("Segoe UI", 20, "bold"), text_color="#00e5ff").pack(pady=10)

        frame = ctk.CTkScrollableFrame(win, width=550, height=300)
        frame.pack(pady=10)

        total = 0
        for p in self.productos:
            subtotal = p.calcular_precio_final()
            fila = f"[{p.tipo}] {p.nombre} | Cant: {p.cantidad} | Precio: ${p.precio} | Desc: {p.descuento}% | Subtotal: ${subtotal:.2f}"
            ctk.CTkLabel(frame, text=fila, anchor="w").pack(fill="x", padx=10, pady=2)
            total += subtotal

        ctk.CTkLabel(win, text="", height=2).pack()
        ctk.CTkLabel(win, text=f"TOTAL: ${total:.2f}", font=("Segoe UI", 18, "bold"), text_color="#00e5ff").pack(pady=10)

    # 🔥 INVENTARIO MODERNO
    def ver_stock(self):
        win = ctk.CTkToplevel(self)
        win.title("Inventario")
        win.geometry("500x400")

        ctk.CTkLabel(win, text="📦 INVENTARIO", font=("Segoe UI", 18, "bold"), text_color="#00e5ff").pack(pady=10)

        frame = ctk.CTkScrollableFrame(win, width=450, height=250)
        frame.pack(pady=10)

        for p in self.productos:
            texto = f"[{p.tipo}] {p.nombre} → Stock disponible: {p.stock}"
            ctk.CTkLabel(frame, text=texto, anchor="w").pack(fill="x", padx=10, pady=3)

# =========================
if __name__ == "__main__":
    app = App()
    app.mainloop()