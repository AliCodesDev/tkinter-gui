from tkinter import *

window = Tk()
window.title("Mile to Km Converter")
window.geometry("300x150")
window.config(padx=20, pady=20)

def button_clicked():
    miles = int(input_request.get())
    kilometers = miles * 1.6
    miles_label['text'] = kilometers



my_label = Label(text="", width=10)
my_label.grid(column=0, row=0)

input_request = Entry(width=8)
input_request.insert(END, string="0") # Add some text to begin with
input_request.grid(column=1, row=0)

my_label = Label(text="Miles")
my_label.grid(column=2, row=0)

my_label = Label(text="is equal to")
my_label.grid(column=0, row=1)

miles_label = Label(text="0")
miles_label.grid(column=1, row=1)

my_label = Label(text="Km")
my_label.grid(column=2, row=1)

my_label = Label(text="", width=10)
my_label.grid(column=0, row=2)

button = Button(text="Calculate", command=button_clicked)
button.grid(column=1, row=2)






window.mainloop()
