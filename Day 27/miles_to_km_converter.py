from tkinter import *

window = Tk()
window.title("Miles to Km Converter")
window.minsize(width=500, height=300)
window.config(padx=20, pady=20)

input = Entry(width=7)
input.grid(row=0, column=1)

miles = Label(text="Miles")
miles.grid(row=0, column=2)

is_equal_to = Label(text="is equal to")
is_equal_to.grid(row=1, column=0)

converted_value = Label(text="0")
converted_value.grid(row=1, column=1)

km = Label(text="Km")
km.grid(row=1, column=2)

def calculate_miles_to_km():
    converted_to_km = float(input.get()) * 1.609
    converted_value.config(text=f"{converted_to_km}")

button = Button(text="Calculate", command=calculate_miles_to_km)
button.grid(row=2, column=1)

window.mainloop()