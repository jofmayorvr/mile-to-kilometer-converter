from tkinter import *

def convert():
    mile = int(mile_input.get())
    kilometer = mile * 1.609
    kilometer = round(kilometer,2)
    label3.config(text=str(kilometer))


screen = Tk()
screen.minsize(100, 100)
screen.title("MileToKilometer")
screen.config(padx=50, pady=100)


button = Button(screen, text="Convert",bg="blue",fg="pink",command=convert)
label = Label(text="Miles")
label1 = Label(text="is equal to")
label2 = Label(text="km")
label3 = Label(text="o")

mile_input = Entry()
mile_input.get()

mile_input.grid(column=4, row=1)
label.grid(column=5, row=1)
label1.grid(column=3, row=2)
label3.grid(column=4, row=2)
label2.grid(column=5, row=2)
button.grid(column=4, row=3)



screen.mainloop()