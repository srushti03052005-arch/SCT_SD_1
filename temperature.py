import tkinter as tk
from tkinter import ttk

def convert_temperature():
    try:
        value = float(entry_value.get())
        from_unit = combo_from.get()
        to_unit = combo_to.get()

        # Convert input temperature to Celsius first
        if from_unit == "Celsius":
            celsius = value
        elif from_unit == "Fahrenheit":
            celsius = (value - 32) * 5/9
        elif from_unit == "Kelvin":
            celsius = value - 273.15

        # Convert Celsius to target unit
        if to_unit == "Celsius":
            result = celsius
        elif to_unit == "Fahrenheit":
            result = (celsius * 9/5) + 32
        elif to_unit == "Kelvin":
            result = celsius + 273.15

        label_result.config(text=f"Result: {result:.2f} {to_unit}")

    except ValueError:
        label_result.config(text="Please enter a valid number!")


# Main window
root = tk.Tk()
root.title("Temperature Converter")
root.geometry("350x250")
root.resizable(False, False)

# Input field
tk.Label(root, text="Enter Temperature:").pack(pady=5)
entry_value = tk.Entry(root, font=("Arial", 12))
entry_value.pack()

# Unit selection
units = ["Celsius", "Fahrenheit", "Kelvin"]

frame = tk.Frame(root)
frame.pack(pady=10)

tk.Label(frame, text="From:").grid(row=0, column=0, padx=5)
combo_from = ttk.Combobox(frame, values=units, state="readonly")
combo_from.grid(row=0, column=1)
combo_from.current(0)

tk.Label(frame, text="To:").grid(row=1, column=0, padx=5)
combo_to = ttk.Combobox(frame, values=units, state="readonly")
combo_to.grid(row=1, column=1)
combo_to.current(1)

# Convert button
btn = tk.Button(root, text="Convert", command=convert_temperature)
btn.pack(pady=10)

# Result Label
label_result = tk.Label(root, text="Result: ", font=("Arial", 12))
label_result.pack(pady=10)

root.mainloop()