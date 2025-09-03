import tkinter as tk
from tkinter import ttk
import sqlite3


def verileri_goster():
    # Önce tabloyu temizle
    for row in tree.get_children():
        tree.delete(row)

    connection = sqlite3.connect("dataBase.db")
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM kisiler")
    sonuclar = cursor.fetchall()
    connection.close()

    # Verileri tabloya ekle
    for satir in sonuclar:
        tree.insert("", tk.END, values=satir)


window = tk.Tk()
window.title("Veritabanı Verileri")

# Tabloyu oluştur
tree = ttk.Treeview(window, columns=(
    "ID", "İsim", "Soyisim", "Yaş"), show="headings")
tree.heading("ID", text="ID")
tree.heading("İsim", text="İsim")
tree.heading("Soyisim", text="Soyisim")
tree.heading("Yaş", text="Yaş")
tree.pack(pady=10)

buton = tk.Button(
    window, text="Verileri Göster", command=verileri_goster)
buton.pack(pady=10)

window.mainloop()