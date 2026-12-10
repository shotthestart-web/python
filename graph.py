from tkinter import*
from tkinter import messagebox
from PIL import Image,ImageTk
root = Tk()
root.title('my photo album')
root .geometry('400x420')
upload = Image.open("2.png")
upload = upload.ressize((300,300))
image = ImageTk.photoImage(upload)
label = Label(root, image=image, bg='light blue')
label.place(x=100, y=20)
label1=Label(root,
             text="Hey User! Welcome to denomination counter application.",
             bg='light blue')
label1.place(relx=0.5,y=340, anchor=CENTER)
def msg():
    MsgBox = messagebox.showinfo(
        "Alert","Do you want to calculatethe denomination count?")
    if MsgBox == 'ok':
        topwin()
button1 = Button(root,
                         text="Let's get started!",
                         command=msg,
                         bg='brown',
                         fg='white')
button1.place(x=260,y=360)
def topwin():
    top = Toplevel()
    top.title("Denominations Calculator")
    top.configure(bg='light gray')
    top.geometry('600x350+50+50')
    label=Label(top, text="Enter total amount",bg='light grey')
    entry = Entry(top)
    lb1 = Label(top,text="Here are number of notes for each denomination",bg='light grey')
    l1 = Label(top,text="200",bg='light grey')
    l2 = Label(top,text="2000",bg='light grey')
    l3 = Label(top, text="100",bg='light grey')
    t1 = Entry(top)
    t2 = Entry(top)
    t3 = Entry(top)
def calculator():
    try:
        global amount
        amount = int(entry.get())
        note2000 = amount //
        https://docs.google.com/presentation/d/1y3NUCn-YgqG6pfl_enNVPhuEr0dGZJ0PRbnHZY-c9sk/edit?usp=sharing