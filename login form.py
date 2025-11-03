import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk

# --- Create main window ---
root = tk.Tk()
root.title("MetroMuscle Gym - Login")
root.geometry("800x500")
root.resizable(False, False)

# --- Load background image ---
try:
    bg_image = Image.open("gym_bg.jpg")
    bg_image = bg_image.resize((800, 500), Image.Resampling.LANCZOS)
    bg_photo = ImageTk.PhotoImage(bg_image)
except Exception as e:
    messagebox.showerror("Error", f"Background image not found!\n{e}")
    root.destroy()
    exit()

bg_label = tk.Label(root, image=bg_photo)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)

# --- Transparent login frame ---
login_frame = tk.Frame(root, bg="black", bd=5)
login_frame.place(relx=0.5, rely=0.5, anchor="center", width=350, height=300)
login_frame.configure(bg="#111111")

# --- Title ---
title = tk.Label(login_frame, text="MetroMuscle Gym", font=("Arial Black", 18, "bold"), fg="#00FF7F", bg="#111111")
title.pack(pady=10)

# --- Username field ---
username_label = tk.Label(login_frame, text="Username", font=("Arial", 12), fg="white", bg="#111111")
username_label.pack(pady=5)
username_entry = tk.Entry(login_frame, font=("Arial", 12), width=25)
username_entry.pack(pady=5)

# --- Password field ---
password_label = tk.Label(login_frame, text="Password", font=("Arial", 12), fg="white", bg="#111111")
password_label.pack(pady=5)
password_entry = tk.Entry(login_frame, font=("Arial", 12), width=25, show="*")
password_entry.pack(pady=5)

# --- Login button ---
def login():
    username = username_entry.get()
    password = password_entry.get()

    if username == "admin" and password == "1234":
        messagebox.showinfo("Login Success", "Welcome to MetroMuscle Gym!")
    else:
        messagebox.showerror("Login Failed", "Invalid username or password.")

login_button = tk.Button(login_frame, text="Login", command=login, font=("Arial", 12, "bold"),
                         bg="#00FF7F", fg="black", width=20)
login_button.pack(pady=20)

root.mainloop()
ASas
