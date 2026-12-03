from tkinter import*
from tkinter import messagebox
from PIL import Image,ImageTk
window = Tk()
window.title('my photo album')
window.geometry('400x420')
title = Label(window, text='my photo album',fg='white',bg='purple',width=40)
title.pack(pady=10)
img_file = Image.open('1.png')
img_file = img_file.resize((300,100 ))
photo = ImageTk.PhotoImage(img_file)
pic = Label(window,image=photo)
pic.pack(pady=5)
def show_message():
    messagebox.showinfo('Great!','You clicked the photo!')
msg_btn = Button(window, text='click to react',bg='blue',fg='white',command=show_message)
msg_btn.pack(pady=5)
def show_detail():
    top = Toplevel()
    top.title('photo Details')
    top.geometry('200x120')
    info = Label(top,text='Taken on:1 june 2025')
    info.pack(pady=10)
    place = Label(top,text='location:My nano house')
    place.pack()
    top.mainloop()
details_btn=Button(window, text='see Details',bg='green', fg='white',command= show_detail)
details_btn.pack(pady=5)
window.mainloop()