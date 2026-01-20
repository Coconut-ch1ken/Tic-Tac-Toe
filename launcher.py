import tkinter as tk
from tkinter import ttk
import subprocess
import webbrowser
import sys
import threading
import time

def run_web():
    # Start Flask API in a separate process or thread
    # Simplest way for this launcher is to run python app.py
    # and then open the browser
    subprocess.Popen([sys.executable, "app.py"])
    time.sleep(1) # Give it a second to start
    webbrowser.open("http://127.0.0.1:5000")
    root.destroy()

def run_desktop():
    subprocess.Popen([sys.executable, "gui.py"])
    root.destroy()

root = tk.Tk()
root.title("Tic Tac Toe Launcher")
root.geometry("300x200")

label = tk.Label(root, text="Select Game Mode", font=('Arial', 16))
label.pack(pady=20)

web_btn = ttk.Button(root, text="Web Version", command=run_web)
web_btn.pack(pady=10, fill='x', padx=50)

desktop_btn = ttk.Button(root, text="Desktop Version", command=run_desktop)
desktop_btn.pack(pady=10, fill='x', padx=50)

root.mainloop()
