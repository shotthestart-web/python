import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk 


root = tk.Tk()
root.title("Tkinter Image, Messagebox & Toplevel Demo")
root.geometry("400x450")


try:
    original_image = Image.open("sample.jpg")
    resized_image = original_image.resize((250, 200))  
    tk_image = ImageTk.PhotoImage(resized_image)

    image_label = tk.Label(root, image=tk_image)
    image_label.pack(pady=15)
except FileNotFoundError:
    error_label = tk.Label(
        root,
        text="Image not found. Place 'sample.jpg' in the same folder.",
        fg="red"
    )
    error_label.pack(pady=20)


def show_popup():
    messagebox.showinfo("Info Popup", "This is a popup message using messagebox.showinfo()!")


def open_extra_window():
    extra_window = tk.Toplevel(root)
    extra_window.title("Extra Information")
    extra_window.geometry("300x150")

    info_label = tk.Label(
        extra_window,
        text="This is a Toplevel window.\nThe main app remains open!",
        pady=20
    )
    info_label.pack()

    close_btn = tk.Button(extra_window, text="Close Window", command=extra_window.destroy)
    close_btn.pack()


popup_button = tk.Button(root, text="Show Popup Message", command=show_popup)
popup_button.pack(pady=10)

toplevel_button = tk.Button(root, text="Open Extra Window", command=open_extra_window)
toplevel_button.pack(pady=10)


root.mainloop()