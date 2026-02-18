import tkinter as tk
from tkinter import messagebox
from tkinter import filedialog
from PIL import Image, ImageTk


class SelfExtractingGuideApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Guide to Create a Self-Extracting Archive with WinRAR")
        self.root.geometry("900x700")
        self.root.resizable(False, False)
        self.root.configure(bg="#1e1e1e")  # Dark background (hacker style)

        # Variables para manejar el paso actual y las imágenes
        self.paso_actual = 1
        self.imagenes = [
            "C:\\Users\\d1se0\\Documents\\safe\\Discord-RAT-Shell\\buildEXE\\images\\paso1.png",  # Imagen paso 1 (Añadir archivo y crear autoextraíble)
            "C:\\Users\\d1se0\\Documents\\safe\\Discord-RAT-Shell\\buildEXE\\images\\paso2.png",  # Imagen paso 2 (Configuración avanzada)
            "C:\\Users\\d1se0\\Documents\\safe\\Discord-RAT-Shell\\buildEXE\\images\\paso3.png",  # Imagen paso 3 (Añadir icono)
            "C:\\Users\\d1se0\\Documents\\safe\\Discord-RAT-Shell\\buildEXE\\images\\paso4.png",  # Imagen paso 4 (Configuración de actualizaciones)
            "C:\\Users\\d1se0\\Documents\\safe\\Discord-RAT-Shell\\buildEXE\\images\\paso5.png",  # Imagen paso 5 (Acceso como administrador)
            "C:\\Users\\d1se0\\Documents\\safe\\Discord-RAT-Shell\\buildEXE\\images\\paso6.png",  # Imagen paso 6 (Descomprimir en carpeta temporal)
            "C:\\Users\\d1se0\\Documents\\safe\\Discord-RAT-Shell\\buildEXE\\images\\paso7.png"   # Imagen paso 7 (Ocultar todo)
        ]

        self.instrucciones = [
            "Paso 1: Añadir al archivo... y seleccionar 'Crear un archivo autoextraíble'.",
            "Paso 2: Luego ve a la pestaña Avanzado y marca la opción autoextraíble.",
            "Paso 3: En la pestaña Instalación, en el campo 'Ejecutar tras la extracción'.\n"
            "Añadir los nombres de los 2 archivos seleccionados 'file1.vbs' y 'file2.exe'",
            "Paso 4: En la pestaña Modos, selecciona 'Descomprimir en una carpeta temporal'\n"
            "Y selecionar la opción 'Ocultar el diálogo de inicio'",
            "Paso 5: En la pestaña 'Texto e icono', selecciona 'Cargar icono desde fichero'.\n"
            "Selecciona el icono que quieres para tu archivo autoextraíble.",
            "Paso 6: En la sección Actualizar, marca 'Extraer y actualizar ficheros'.\n"
            "Luego selecciona 'Sobreescribir todos los ficheros'.",
            "Paso 7: Regresa a la pestaña Avanzado y selecciona\n"
            "'Solicitar acceso como administrador'."
        ]

        # Create the interface widgets
        self.create_widgets()

    def create_widgets(self):
        """ Create the widgets for the window """
        # Label to display the instruction of the current step
        self.label_instruction = tk.Label(self.root, text=self.instructions[self.current_step - 1],
                                         font=("Consolas", 14), fg="#00FF00", bg="#1e1e1e", justify=tk.LEFT)
        self.label_instruction.pack(pady=20, padx=20)

        # Image to display the step visually
        self.image_step = self.load_image(self.images[self.current_step - 1])
        self.label_image = tk.Label(self.root, image=self.image_step, bd=0, relief="flat")
        self.label_image.pack(pady=20)

        # Buttons to move forward or backward
        self.button_back = tk.Button(self.root, text="<< Back", command=self.back, state=tk.DISABLED,
                                    font=("Arial", 12), fg="#FFFFFF", bg="#333333", relief="flat", width=10)
        self.button_back.pack(side=tk.LEFT, padx=40)

        self.button_next = tk.Button(self.root, text="Next >>", command=self.next,
                                    font=("Arial", 12), fg="#FFFFFF", bg="#00FF00", relief="flat", width=12)
        self.button_next.pack(side=tk.RIGHT, padx=40)

        # Hover effect for buttons
        self.button_back.bind("<Enter>", self.on_hover_back)
        self.button_back.bind("<Leave>", self.on_leave_back)
        self.button_next.bind("<Enter>", self.on_hover_next)
        self.button_next.bind("<Leave>", self.on_leave_next)

    def load_image(self, path):
        """ Load and resize the image """
        try:
            image = Image.open(path)
            image = image.resize((400, 450), Image.Resampling.LANCZOS)
            return ImageTk.PhotoImage(image)
        except Exception as e:
            messagebox.showerror("Error", f"Could not load image {path}: {e}")
            return None

    def next(self):
        """ Function to advance to the next step """
        if self.current_step < len(self.instructions):
            self.current_step += 1
            self.update_step()

    def back(self):
        """ Function to go back to the previous step """
        if self.current_step > 1:
            self.current_step -= 1
            self.update_step()

    def update_step(self):
        """ Update the instruction and image based on the current step """
        # Update instructions
        self.label_instruction.config(text=self.instructions[self.current_step - 1])

        # Update the image
        self.image_step = self.load_image(self.images[self.current_step - 1])
        self.label_image.config(image=self.image_step)

        # Enable or disable buttons
        if self.current_step == 1:
            self.button_back.config(state=tk.DISABLED)
        else:
            self.button_back.config(state=tk.NORMAL)

        if self.current_step == len(self.instructions):
            self.button_next.config(state=tk.DISABLED)
        else:
            self.button_next.config(state=tk.NORMAL)

    def on_hover_back(self, event):
        """ Hover effect for the Back button """
        self.button_back.config(bg="#444444")

    def on_leave_back(self, event):
        """ Restore background color when leaving the Back button """
        self.button_back.config(bg="#333333")

    def on_hover_next(self, event):
        """ Hover effect for the Next button """
        self.button_next.config(bg="#00CC00")

    def on_leave_next(self, event):
        """ Restore background color when leaving the Next button """
        self.button_next.config(bg="#00FF00")


# Create the main window
root = tk.Tk()

# Create the application
app = SelfExtractingGuideApp(root)

# Run the application
root.mainloop()
