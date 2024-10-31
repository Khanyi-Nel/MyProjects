import tkinter as tk
from tkinter import ttk

# Conversion factors for distances (to meters), weights (to kilograms), and temperatures.
conversion_factors = {
    'distance': {
        'Millimeters': 0.001,
        'Centimeters': 0.01,
        'Meters': 1,
        'Kilometers': 1000,
        'Inches': 0.0254,
        'Feet': 0.3048,
        'Yards': 0.9144,
        'Miles': 1609.34,
    },
    'weight': {
        'Milligrams': 0.000001,
        'Grams': 0.001,
        'Kilograms': 1,
        'Ounces': 0.0283495,
        'Pounds': 0.453592,
        'Stones': 6.35029,
        'Tons': 1000,
    },
    'temperature': {}  # Special handling for temperature
}

# Conversion functions
def convert_distance(value, from_unit, to_unit):
    meters = value * conversion_factors['distance'][from_unit]
    return meters / conversion_factors['distance'][to_unit]

def convert_weight(value, from_unit, to_unit):
    kilograms = value * conversion_factors['weight'][from_unit]
    return kilograms / conversion_factors['weight'][to_unit]

def convert_temperature(value, from_unit, to_unit):
    if from_unit == 'Celsius':
        if to_unit == 'Fahrenheit':
            return value * 9/5 + 32
        elif to_unit == 'Kelvin':
            return value + 273.15
    elif from_unit == 'Fahrenheit':
        if to_unit == 'Celsius':
            return (value - 32) * 5/9
        elif to_unit == 'Kelvin':
            return (value - 32) * 5/9 + 273.15
    elif from_unit == 'Kelvin':
        if to_unit == 'Celsius':
            return value - 273.15
        elif to_unit == 'Fahrenheit':
            return (value - 273.15) * 9/5 + 32
    return value

# GUI setup
class UnitConverterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Unit Converter")
        self.root.geometry("400x300")

        # Header
        header = tk.Label(root, text="Unit Converter", font=("Arial", 16))
        header.pack(pady=10)

        # Dropdown for conversion type
        self.conversion_type = tk.StringVar(value="distance")
        type_label = tk.Label(root, text="Conversion Type:")
        type_label.pack()
        type_menu = ttk.Combobox(root, textvariable=self.conversion_type, values=["distance", "weight", "temperature"])
        type_menu.pack()
        type_menu.bind("<<ComboboxSelected>>", self.update_units)

        # Input for value
        self.input_value = tk.DoubleVar()
        input_label = tk.Label(root, text="Enter Value:")
        input_label.pack()
        input_entry = tk.Entry(root, textvariable=self.input_value)
        input_entry.pack()

        # From unit dropdown
        self.from_unit = tk.StringVar()
        from_label = tk.Label(root, text="From Unit:")
        from_label.pack()
        self.from_unit_menu = ttk.Combobox(root, textvariable=self.from_unit)
        self.from_unit_menu.pack()

        # To unit dropdown
        self.to_unit = tk.StringVar()
        to_label = tk.Label(root, text="To Unit:")
        to_label.pack()
        self.to_unit_menu = ttk.Combobox(root, textvariable=self.to_unit)
        self.to_unit_menu.pack()

        # Convert button
        convert_button = tk.Button(root, text="Convert", command=self.perform_conversion)
        convert_button.pack(pady=10)

        # Output label
        self.output_label = tk.Label(root, text="Result: ")
        self.output_label.pack()

        # Initialize unit options
        self.update_units()

    def update_units(self, event=None):
        """Updates the 'from' and 'to' unit dropdowns based on selected conversion type."""
        conversion_type = self.conversion_type.get()
        units = list(conversion_factors[conversion_type].keys()) if conversion_type != 'temperature' else ['Celsius', 'Fahrenheit', 'Kelvin']
        self.from_unit_menu['values'] = units
        self.to_unit_menu['values'] = units
        self.from_unit.set(units[0])
        self.to_unit.set(units[1])

    def perform_conversion(self):
        """Performs the unit conversion based on user input."""
        try:
            value = self.input_value.get()
            from_unit = self.from_unit.get()
            to_unit = self.to_unit.get()
            conversion_type = self.conversion_type.get()

            if conversion_type == 'distance':
                result = convert_distance(value, from_unit, to_unit)
            elif conversion_type == 'weight':
                result = convert_weight(value, from_unit, to_unit)
            elif conversion_type == 'temperature':
                result = convert_temperature(value, from_unit, to_unit)
            else:
                result = "Error: Invalid conversion type"

            self.output_label.config(text=f"Result: {result:.2f} {to_unit}")
        except Exception as e:
            self.output_label.config(text="Error: Invalid input")

# Run the app
if __name__ == "__main__":
    root = tk.Tk()
    app = UnitConverterApp(root)
    root.mainloop()
