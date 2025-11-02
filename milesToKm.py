from tkinter import *
from math import *


def convert(): #Function that converts miles into kilometers.  It takes one argument which is an integer of how many miles you want to convert into kilometers.  The function returns the result as a string in this format: "X miles = Y km".  Where X and Y are integers representing the number of miles and kilometers respectively.
    number = miles_entry.get()
    try:
        miles_number = float(number)
        km_number.config(text = round(miles_number * 1.6, 2))
        error_label.config(text = "")
    except ValueError:
        error_label.config(text="Invalid Input!⚠️")
        km_number.config(text ="--")



window = Tk()
window.title("Mile to Km Converter")
window.geometry('500x250')
window.config(padx=30,pady=30)

miles_entry = Entry(width=10, font = ("Arial", 20, "bold"), bg="light green")
miles_entry.insert(0, "1")
miles_entry.grid(row = 0, column = 1)
miles_entry.focus()

miles_label = Label(text="Miles",font=('Times', 20))
miles_label.grid(row = 0, column = 2)
miles_label.config(padx=5, pady= 5)

equalto_label = Label(text="is equal to: ", font = ("Arial", 20))
equalto_label.grid(row = 1, column = 0)

km_number = Label(text="1.6", font = ("Times New Roman", 20, "bold"), bg = "dark green", fg = "white")
km_number.grid(row = 1, column = 1)
equalto_label.config(padx = 5, pady = 5)

km_label = Label(text="KM", font = ("Times New Roman", 20))
km_label.grid(row = 1, column = 2)

calculate_button = Button(text='Calculate', width = 10, font = ("Arial", 15,), command= convert, bg= "light blue")
 #Button to calculate the result and display it in a label.
calculate_button.grid(row = 2, column = 1)

error_label = Label(text= "", font =("Times New Roman", 20, "italic"))
error_label.grid(row=3,columnspan=3)
error_label.config(padx=20, pady = 20)

window.mainloop()