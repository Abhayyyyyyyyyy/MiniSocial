import tkinter as tk
from tkinter import messagebox, scrolledtext
import json
import os
import hashlib
from datetime import datetime

# File paths
USERS_FILE = "users.json"
POSTS_FILE = "posts.json"

# Create JSON files if they don't exist
if not os.path.exists(USERS_FILE):
    with open(USERS_FILE, "w") as f:
        json.dump({}, f)

if not os.path.exists(POSTS_FILE):
    with open(POSTS_FILE, "w") as f:
        json.dump([], f)

# Helper functions
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def load_users():
    with open(USERS_FILE, "r") as f:
        return json.load(f)

def save_users(users):
    with open(USERS_FILE, "w") as f:
        json.dump(users, f, indent=4)

def load_posts():
    with open(POSTS_FILE, "r") as f:
        return json.load(f)

def save_posts(posts):
    with open(POSTS_FILE, "w") as f:
        json.dump(posts, f, indent=4)

# Signup function
def signup():
    username = username_entry.get()
    password = password_entry.get()
    if not username or not password:
        messagebox.showwarning("Warning", "Enter username and password")
        return
    users = load_users()
    if username in users:
        messagebox.showerror("Error", "Username already exists")
        return
    users[username] = hash_password(password)
    save_users(users)
    messagebox.showinfo("Success", "Signup successful! You can now login.")

# Login function
def login():
    username = username_entry.get()
    password = password_entry.get()
    users = load_users()
    if username in users and users[username] == hash_password(password):
        messagebox.showinfo("Success", f"Welcome {username}!")
        login_window.destroy()
        open_main_window(username)
    else:
        messagebox.showerror("Error", "Invalid username or password")

# Open main app window
def open_main_window(username):
    def post_message():
        msg = message_entry.get()
        if not msg:
            messagebox.showwarning("Warning", "Enter a message")
            return
        posts = load_posts()
        posts.append({
            "username": username,
            "message": msg,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })
        save_posts(posts)
        message_entry.delete(0, tk.END)
        load_feed()

    def load_feed():
        posts = load_posts()
        feed_text.config(state="normal")
        feed_text.delete(1.0, tk.END)
        for post in reversed(posts):
            feed_text.insert(tk.END, f"{post['username']} ({post['timestamp']}):\n{post['message']}\n\n")
        feed_text.config(state="disabled")

    main_window = tk.Tk()
    main_window.title("Mini Social Media App")
    main_window.geometry("500x500")

    tk.Label(main_window, text=f"Logged in as: {username}", font=("Arial", 12)).pack(pady=5)

    message_entry = tk.Entry(main_window, width=50)
    message_entry.pack(pady=5)

    tk.Button(main_window, text="Post Message", command=post_message).pack(pady=5)

    feed_text = scrolledtext.ScrolledText(main_window, width=60, height=20, state="disabled")
    feed_text.pack(pady=10)

    load_feed()
    main_window.mainloop()

# Login/Signup window
login_window = tk.Tk()
login_window.title("Mini Social Media App - Login / Signup")
login_window.geometry("350x200")

tk.Label(login_window, text="Username:").pack(pady=5)
username_entry = tk.Entry(login_window, width=30)
username_entry.pack(pady=5)

tk.Label(login_window, text="Password:").pack(pady=5)
password_entry = tk.Entry(login_window, show="*", width=30)
password_entry.pack(pady=5)

tk.Button(login_window, text="Login", command=login).pack(pady=5)
tk.Button(login_window, text="Signup", command=signup).pack(pady=5)

login_window.mainloop()
