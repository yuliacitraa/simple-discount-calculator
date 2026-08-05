import tkinter as tk

def calculate():
    try:
        price_value = float(price.get().replace(".", ""))
        discountValue = float(discount.get().replace("%", ""))

        if price_value < 0 or discountValue < 0:
            label_output.config(text="Price or Discount cannot be lower than 0!")
            return
        elif discountValue > 100:
            label_output.config(text="Discount cannot be more than 100%!")
            return
        else:
            final_price = price_value - (price_value * discountValue / 100)
        
        formatted_price = f"{final_price:,.0f}".replace(",", ".")
        label_output.config(text=f"Final Price: Rp. {formatted_price}")
    except:
        label_output.config(text="Input not Valid!")

def formatted_price(event):
    value = price.get().replace(".", "")
    
    if value.isdigit():
        formatted = f"{int(value):,}".replace(",", ".")
        
        price.delete(0, tk.END)
        price.insert(0, formatted)

root = tk.Tk()
root.title("Discount Calculator")
root.geometry("350x300")
root.resizable(False, False)

frame = tk.Frame(root)
frame.pack(expand=True)

# Price
label1 = tk.Label(frame, text="Original Price (Rp):")
label1.pack(pady=5)

price = tk.Entry(frame, width=30)
price.pack(pady=5)
price.bind("<KeyRelease>", formatted_price)

# Discount
label2 = tk.Label(frame, text="Discount (%):")
label2.pack(pady=5)

discount = tk.Entry(frame, width=30)
discount.pack(pady=5)

# Button
button = tk.Button(frame, text="Calculate", bg="#a3c8ff", command=calculate)
button.pack(pady=5)

# Output
label_output = tk.Label(frame, font=("Arial", 12), text="Final Price")
label_output.pack(pady=10)

root.mainloop()