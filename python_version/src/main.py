import os
import shutil
import platform
import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.withdraw()

translation_client = "client_local_English.dat"
translation_dir = "raw"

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
        confirmation = messagebox.askyesno(
            "Confirmar", "¿Seguro que quieres eliminar la traducción?"
        )
        if confirmation:
            os.remove(client_dir)
            shutil.rmtree(raw_dir)
        else:
            messagebox.showinfo("Info", "Traducción no eliminada")
    else:
        messagebox.showinfo("Info", "Juego no instalado")
else:
    test_file = os.path.join("/home/dalek/test/", "test.txt")
    if os.path.exists(test_file):
        confirmation = messagebox.askyesno(
            "Confirmar", "¿Seguro que quieres eliminar la traducción?"
        )
        if confirmation:
            os.remove(test_file)
    else:
        messagebox.showinfo("Info", "El archivo no existe")
