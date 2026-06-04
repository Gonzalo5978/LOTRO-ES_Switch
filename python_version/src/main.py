import os
import shutil
import platform
import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("LOTRO-ES_Switch")
root.geometry("400x200")

tk.Label(root, text="Versión del juego: [Falta implementar]").pack(pady=5)
tk.Label(root, text="Versión de la traducción: [Falta implementar]").pack(pady=5)

# ES translation files
translation_client = "client_local_English.dat"
translation_dir = "raw"


def translation_off():
    confirmation = messagebox.askyesno(
        "Confirmar", "¿Seguro que quieres eliminar la traducción?"
    )
    if confirmation:
        if platform.system() == "Windows":
            client_dir = os.path.join(
                "C:\\Program Files (x86)\\StandingStoneGames\\The Lord of the Rings Online",
                translation_client,
            )
            raw_dir = os.path.join(
                "C:\\Program Files (x86)\\StandingStoneGames\\The Lord of the Rings Online",
                translation_dir,
            )

            if os.path.exists(client_dir):
                os.remove(client_dir)
                shutil.rmtree(raw_dir)
            else:
                messagebox.showinfo("Info", "El archivo no existe")

        else:
            test_file = os.path.join("/home/$USER/test/", "test.txt")
            if os.path.exists(test_file):
                os.remove(test_file)
            else:
                messagebox.showinfo("Info", "El archivo no existe")
    else:
        messagebox.showinfo("Info", "Traducción no eliminada")


def translation_on():
    messagebox.showinfo("Info", "Función no implementada")


# Buttons
frame_buttons = tk.Frame(root)
frame_buttons.pack(pady=20)

tk.Button(frame_buttons, text="Desactivar traducción", command=translation_off).pack(
    side=tk.LEFT, padx=10
)
tk.Button(frame_buttons, text="Activar traducción", command=translation_on).pack(
    side=tk.LEFT, padx=10
)

root.mainloop()
