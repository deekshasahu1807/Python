from tkinter import *
from tkinter import messagebox
from random import choices, sample, choice, randint, shuffle
import pyperclip

SAVED_PASSWORD_DATA = "Website  | Username  | Password"
BIG_ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
SMALL_ALPHABET = "abcdefghijklmnopqrstuvwxyz"
DIGITS = "0123456789"
CHARACTER = "@#$%^&*"

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

# ---------------------------- PASSWORD GENERATOR ------------------------------- #

def generate_password_fn():
        # print("Generating Password")
        # password_input.delete(0, END)
    #     generated_password = "".join(choices(BIG_ALPHABET))
    #     generated_password += "".join(sample(SMALL_ALPHABET, k=4))
    #     generated_password += "".join(choices(CHARACTER))
    #     generated_password += "".join(sample(DIGITS, k=4))
    #     print(generated_password)
    #     password_input.insert(0, generated_password)

    password_input.delete(0, END)
    password_list = []
    password_list += [choice(letters) for _ in range(randint(8, 10))]
    password_list += [choice(symbols) for _ in range(randint(2, 4))]
    password_list += [choice(numbers) for _ in range(randint(2, 4))]
    shuffle(password_list)
    generated_password = "".join(password_list)
    print(f"Your password is: {generated_password}")
    pyperclip.copy(generated_password)
    password_input.insert(0, generated_password)

# ---------------------------- SAVE PASSWORD ------------------------------- #

def save_password_fn():
    print("Save Password")
    website_data = website_input.get()
    username_data = email_username_input.get()
    password_data = password_input.get()

    if len(website_data) == 0 or len(password_data) == 0:
        messagebox.showinfo("Oops", "Please make sure you have not left any fields empty!")
    else:
        is_ok = messagebox.askokcancel(title=website_data, message=f"These are the details entered: \nEmail: {username_data}"
                                                           f"\nPassword: {password_data}\nIs it okay to save them?")
        if is_ok:
            global SAVED_PASSWORD_DATA
            SAVED_PASSWORD_DATA += f"\n{website_data}  | {username_data}  | {password_data}"

            with open("data.txt", "a") as saved_password_file:
                saved_password_file.write(SAVED_PASSWORD_DATA)
            website_input.delete(0, END)
            password_input.delete(0, END)

# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.title("Password Manager")
window.config(padx=50, pady=50)

canvas = Canvas(width=200, height=200, highlightthickness=0)
logo = PhotoImage(file="logo.png")
canvas.create_image(100, 100, image=logo)
canvas.grid(row=0, column=1)

website = Label(text="Website:")
website.grid(row=1, column=0)

website_input = Entry(width=35)
website_input.grid(row=1, column=1, columnspan=2)
website_input.focus()

email_username = Label(text="Email/Username:")
email_username.grid(row=2, column=0)

email_username_input = Entry(width=35)
email_username_input.grid(row=2, column=1, columnspan=2)
email_username_input.focus()
email_username_input.insert(0, "sahu1807deeksha@gmail.com")

password = Label(text="Password:")
password.grid(row=3, column=0)

password_input = Entry(width=20)
password_input.grid(row=3, column=1)

generate_btn = Button(text="Generate Password", width=11, command=generate_password_fn)
generate_btn.grid(row=3, column=2)

add_btn = Button(text="Add", width=33, command=save_password_fn)
add_btn.grid(row=4, column=1, columnspan=2)

window.mainloop()

