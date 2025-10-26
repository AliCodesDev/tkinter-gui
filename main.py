import tkinter
from tkinter import Entry


def button_clicked():
    print('i got clicked')
    # my_label["text"] = 'button got clicked'
    my_label['text'] = input_request.get()


window = tkinter.Tk()
window.title("My first GUI")
window.minsize(width=500, height=300)
window.config(padx=20, pady=20)  # Padding

# Label

my_label = tkinter.Label(text="I am a Label", font=('Arial', 24, 'bold'))
my_label["text"] = 'new text'
my_label.config(text='new text')
# my_label.pack()  # the label won't show up without the pack
my_label.grid(column=0, row=0)
my_label.config(padx=50, pady=50)  # Padding

# Button

button = tkinter.Button(text="Click me", command=button_clicked)
# button.pack()
button.grid(column=1, row=1)

new_button = tkinter.Button(text='New Button')
new_button.grid(column=2, row=0)

# Entry

input_request = tkinter.Entry(width=10)
# input_request.pack()
input_request.grid(column=3, row=2)

window.mainloop()
