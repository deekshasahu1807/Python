from tkinter import *
import playground
# import Other_Tkinter_Widgets
import miles_to_km_converter

# # Create a screen
window = Tk()
window.title("My first GUI Program")
window.minsize(width=500, height=300)
window.config(padx=100, pady=200)

# Create a label
label = Label(text="My first Label", font=("Arial", 20, "bold"))
label.config(text="First label", padx=100)
# This is mandatory to show the label on the window (label.pack())
# We can use 'side' to define which side the label must be placed like left, right, center,
# or 'expand' true or false so that the label will display at the center of the screen
# considering all the space of the window
# label.pack()
# label.pack(side=LEFT)

# GUI Manager: pack(), place() or grid() are used to show the widgets on the window/screen

# place() manager is used to keep the widget at wherever position you want
# and not just left, right, bottom or center
# label.place(x=0, y=0)

# grid() manager is pretty easier one to use, where you just have to define the row & column
label.grid(row=0, column=0)

# We can use both the ways to set a text of label in tkinter
# label['text'] = 'Setting new text using assign value'
# label.config(text='Setting new text using assign value')

playground = playground.Playground(swing=6, slide=3, gym='Yes')

result = playground.add(2, 3, 5, 7, 3)
print(result)

res = playground.calculate(add=3, multiply=5)
print(res)

def button_clicked():
    print("I got clicked!!!")
    label.config(text='Button got clicked')
    label.config(text=input_val.get())

# Use tkinter button
new_button = Button(window, text="New Button", command=button_clicked)
new_button.grid(row=0, column=2)

button = Button(bg="white", text="Click Me", activebackground="aqua", command=button_clicked)
# button.pack()
button.grid(row=1, column=1)

# Enter are basically inputs from tkinter package
input_val = Entry(width=10)
# input_val.pack()
input_val.grid(row=2, column=3)


# It has plenty of other widgets
# other_Tkinter_Widgets = Other_Tkinter_Widgets()

window.mainloop()