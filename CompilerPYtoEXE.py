# -*- coding: utf-8 -*-
import subprocess
import tkinter as tk
from tkinter import messagebox
from tkinter import filedialog
from tkinter import Toplevel
from tkinter import ttk  # Importar ttk para usar Progressbar
import threading
from PIL import Image, ImageTk
import os
import sys
import shutil

def compile_to_exe():
    # Get the entered Bot Token and Server ID
    bot_token = entry_token.get()
    server_id = entry_server.get()

    if not bot_token or not server_id:
        messagebox.showerror("Error", "Please enter both parameters: Bot Token and Server ID.")
        return

    # Open the existing Python file to edit it
    file_path = filedialog.askopenfilename(
        defaultextension=".py",
        filetypes=[("Python Files", "*.py")],
        title="Select bot file"
    )

    if not file_path:
        return  # If user cancels, do nothing

    # Create a pop-up window to display the progress bar and image
    progress_window = Toplevel()
    progress_window.title("Compiling...")
    progress_window.geometry("500x150")
    progress_window.configure(bg="#2E2E2E")
    progress_window.resizable(False, False)

    # Add the devil image
    try:
        # Get the absolute path of the script directory
        script_dir = os.path.dirname(os.path.abspath(__file__))  # Script directory
        image_path = os.path.join(script_dir, "logoCompiler/diablo_emote.png")  # Absolute path to image

        diablo_img = Image.open(image_path)  # Open the image
        diablo_img = diablo_img.resize((50, 50))  # Resize the image
        diablo_photo = ImageTk.PhotoImage(diablo_img)
        
        # Create and display the label with the image
        label_diablo = tk.Label(progress_window, image=diablo_photo, bg="#2E2E2E")
        label_diablo.image = diablo_photo
        label_diablo.pack(pady=10)

    except FileNotFoundError:
        messagebox.showerror("Error", "Could not find the devil image. Make sure the path is correct.")
        return
    
    # Create the progress bar
    progress_bar = ttk.Progressbar(progress_window, orient="horizontal", length=400, mode="indeterminate")  # Use ttk
    progress_bar.pack(pady=10)
    progress_bar.start()

    # Function to perform the compilation
    def compile_process():
        try:
            # Read the file content with UTF-8 encoding
            with open(file_path, "r", encoding="utf-8") as file:
                file_content = file.read()

            # Replace the bot_token and server_id values in the file
            file_content = file_content.replace('bot_token = "{bot_token}"', f'bot_token = "{bot_token}"')
            file_content = file_content.replace('server_id = "{server_id}"', f'server_id = "{server_id}"')

            # Save the file with modifications using UTF-8
            with open(file_path, "w", encoding="utf-8") as file:
                file.write(file_content)

            # Allow the user to select a folder to save the executable
            output_directory = filedialog.askdirectory(title="Select the destination folder for the executable")
            if not output_directory:
                raise ValueError("No destination folder selected.")

            #################################################################
            #           AUTOMATIC PYINSTALLER DETECTION                      #
            #################################################################

            # Try to find pyinstaller automatically
            pyinstaller_path = shutil.which("pyinstaller")
            use_python_module = False
            
            # If not found in PATH, try using Scripts of the current Python
            if not pyinstaller_path:
                python_dir = os.path.dirname(sys.executable)
                scripts_dir = os.path.join(python_dir, "Scripts")
                pyinstaller_exe = os.path.join(scripts_dir, "pyinstaller.exe")
                
                if os.path.exists(pyinstaller_exe):
                    pyinstaller_path = pyinstaller_exe
                else:
                    # Use python -m PyInstaller as fallback
                    pyinstaller_path = sys.executable
                    use_python_module = True
            
            # Build the complete command
            if use_python_module:
                # Use python -m PyInstaller (more reliable)
                command = f'"{pyinstaller_path}" -m PyInstaller --onefile --noconsole --distpath "{output_directory}" "{file_path}"'
            else:
                # Use pyinstaller.exe directly
                command = f'"{pyinstaller_path}" --onefile --noconsole --distpath "{output_directory}" "{file_path}"'

            # Run pyinstaller as a single string
            subprocess.run(command, shell=True, check=True)

            # Close the progress window when done
            progress_window.destroy()
            messagebox.showinfo("Success", f"The .exe file was generated successfully in the folder: {output_directory}")

        except Exception as e:
            progress_window.destroy()
            messagebox.showerror("Error", f"There was a problem: {e}")

    # Run the compilation in a separate thread to not block the GUI
    compile_thread = threading.Thread(target=compile_process)
    compile_thread.start()


# Create the GUI
root = tk.Tk()
root.title("Bot Compiler")
root.geometry("500x400")
root.configure(bg="#2E2E2E")
root.resizable(False, False)

# Modern style
style_font = ("Arial", 14)
style_fg = "#00FF00"
style_bg = "#2E2E2E"
button_fg = "#FFFFFF"
button_bg = "#4CAF50"
button_hover = "#45a049"

# Add a title
label_title = tk.Label(root, text="Bot Compiler", font=("Arial", 20, "bold"), fg=style_fg, bg=style_bg)
label_title.pack(pady=20)

# Bot Token
label_token = tk.Label(root, text="Bot Token:", font=style_font, fg=style_fg, bg=style_bg)
label_token.pack(pady=10)

entry_token = tk.Entry(root, width=40, font=style_font, fg=style_fg, bg="#1C1C1C", insertbackground=style_fg, relief="flat", bd=0)
entry_token.pack(pady=10)

# Server ID
label_server = tk.Label(root, text="Server ID:", font=style_font, fg=style_fg, bg=style_bg)
label_server.pack(pady=10)

entry_server = tk.Entry(root, width=40, font=style_font, fg=style_fg, bg="#1C1C1C", insertbackground=style_fg, relief="flat", bd=0)
entry_server.pack(pady=10)

# Compile button
def on_hover(event):
    compile_button.config(bg=button_hover)

def on_leave(event):
    compile_button.config(bg=button_bg)

compile_button = tk.Button(root, text="Compile to .exe", font=("Arial", 16, "bold"), fg=button_fg, bg=button_bg, relief="flat", command=compile_to_exe)
compile_button.pack(pady=30)

# Hover effect
compile_button.bind("<Enter>", on_hover)
compile_button.bind("<Leave>", on_leave)

root.mainloop()
