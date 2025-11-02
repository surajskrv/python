from tkinter import *
from tkinter import messagebox
from random import randint ,choice ,shuffle
import pyperclip

# Random password generator
def randomPassword():
    lower_alpha = list("abcdefghijklmnopqrstuvwxyz")
    upper_alpha = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    num = list("0123456789")
    symbol = list("!#$%&*+-./<?>@=_")

    password_list = [choice(num) for _ in range(randint(3,4))] + [choice(lower_alpha) for _ in range(randint(3,4))] + [choice(upper_alpha) for _ in range(randint(2,4))] + [choice(symbol) for _ in range(randint(2,2))]
    shuffle(password_list)
    randPass = "".join(password_list)
    password_entry.insert(0,randPass)
    pyperclip.copy(randPass)


def save():

    website = website_entry.get()
    email = email_entry.get()
    password = password_entry.get()

    if len(website) == 0 or len(password) == 0:
        messagebox.showinfo(title="Opps", message = "Please make sure you haven't left any field empty!")
    else:
        is_ok = messagebox.askokcancel(title= website, message = f"Is all the details are correct\nEmail : {email}\nPassword : {password}\nIs it ok to save.")
        
        if is_ok:
            with open("Projects/data.txt", "a") as data_file:
                data_file.write(f"{website} | {email} | {password}\n")
                website_entry.delete(0, END)
                email_entry.delete(0,END)
                password_entry.delete(0,END)

window = Tk()
window.title("Password Generator")
window.config(padx=30, pady= 30)

canvas = Canvas(height = 200 , width = 200)
logo_img = PhotoImage(file ="Projects/logo_manage.png")
canvas.create_image(100,100, image = logo_img)
canvas.grid(row = 0 , column= 1)

website_label = Label(text= "Website: ")
website_label.grid(row =1 ,column = 0)
email_label = Label(text = "Email:")
email_label.grid(row=2,column = 0)
password_label = Label(text = "Password:")
password_label.grid(row = 3 , column = 0 )

website_entry = Entry(width = 35)
website_entry.focus()
website_entry.grid(row = 1 ,column =1, columnspan=2)
email_entry = Entry(width = 35)
email_entry.grid(row = 2 , column = 1, columnspan= 2)
email_entry.insert(0,"sam@gmail.com")
password_entry = Entry(width = 21)
password_entry.grid(row = 3 ,column = 1)

generate_password_button = Button(text="Generate Password", command=randomPassword)
generate_password_button.grid(row= 3, column = 2)
add_button = Button(text = "add", width = 36, command = save)
add_button.grid(row = 4 ,column = 1, columnspan= 2)

window.mainloop()