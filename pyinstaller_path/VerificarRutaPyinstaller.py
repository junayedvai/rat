import os
import subprocess
import tkinter as tk
from tkinter import messagebox
import pyperclip
import re

# Function to run PyInstaller and get the absolute path
def run_pyinstaller():
    try:
        # Get the directory where the Python script is running
        script_dir = os.path.dirname(os.path.abspath(__file__))

        # Run pyinstaller in the same directory where the script is
        process = subprocess.Popen(
            ['pyinstaller', '--version'],  # Use '--version' to verify if pyinstaller works correctly
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            cwd=script_dir  # Set the working directory to the script directory
        )

        # Get the output and errors from the command
        stdout, stderr = process.communicate()

        # Check if there was an error
        if process.returncode == 0:
            # If no error, pyinstaller is working correctly
            absolute_path = os.path.abspath(script_dir)  # Get the path of the current script directory
            show_window(f"PyInstaller is working correctly.\n\nYou can use pyinstaller from this directory:\n{absolute_path}", absolute_path)
        else:
            # If there is an error, search for the error path
            error_message = stderr.decode("utf-8")
            # Use a regular expression to find the path within the error message
            match = re.search(r"(C:\\[^\\]+\\Scripts\\pyinstaller\.py)", error_message)
            if match:
                # Extract the path from the error
                error_path = match.group(1)
                show_window(f"There was an error with PyInstaller. The pyinstaller.py file might be in this path:\n{error_path}", error_path)
            else:
                # If we don't find the path, display the full error
                show_window(f"There was an error with PyInstaller:\n{error_message}", None)

    except Exception as e:
        # If a general error occurs, display it
        messagebox.showerror("Error", f"An error occurred while running PyInstaller:\n{str(e)}")

# Function to display a window with the path and the option to copy it
def show_window(message, path):
    # Create the main window
    window = tk.Tk()
    window.title("PyInstaller Result")
    window.geometry("700x450")
    window.config(bg="#1a1a1a")  # Dark background, typical hacker aesthetic
    
    # Title at the top
    label_title = tk.Label(
        window,
        text="PyInstaller Status",
        font=("Courier New", 18, "bold"),
        bg="#1a1a1a",
        fg="#33ff33",  # Bright green
        pady=10
    )
    label_title.pack(pady=10)
    
    # Label with the message
    label_message = tk.Label(
        window,
        text=message,
        font=("Courier New", 12),
        bg="#1a1a1a",
        fg="#d1d1d1",  # Light gray text color
        justify="left",
        padx=20,
        pady=10
    )
    label_message.pack(pady=10)
    
    # If there is a path, add a button to copy it to the clipboard
    if path:
        def copy_to_clipboard():
            pyperclip.copy(path)
            messagebox.showinfo("Copied", "The path has been copied to the clipboard.")
        
        # Button to copy the path
        button_copy = tk.Button(
            window,
            text="Copy to Clipboard",
            font=("Courier New", 12),
            command=copy_to_clipboard,
            bg="#4CAF50",  # Hacker green
            fg="white",
            relief="flat",
            padx=20,
            pady=10,
            bd=0,  # No border
            activebackground="#388E3C",  # Color when button is pressed
            activeforeground="white"
        )
        button_copy.pack(pady=20)
    
    # Exit button
    button_exit = tk.Button(
        window,
        text="Exit",
        font=("Courier New", 12),
        command=window.quit,
        bg="#ff3333",  # Bright red
        fg="white",
        relief="flat",
        padx=20,
        pady=10,
        bd=0,  # No border
        activebackground="#D32F2F",  # Color when button is pressed
        activeforeground="white"
    )
    button_exit.pack(pady=10)
    
    # Console background with shadow effect to give terminal appearance
    window.lift()
    window.attributes("-topmost", True)  # Keep window always on top
    window.after(100, lambda: window.attributes("-topmost", False))  # Make it not always on top after a few seconds

    window.mainloop()

# Run the script
if __name__ == "__main__":
    run_pyinstaller()
