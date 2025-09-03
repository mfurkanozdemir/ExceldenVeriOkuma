import tkinter as tk
from tkinter import ttk
import sqlite3

def filtrele():
    for i in tablo.get_children():
        tablo.delete(i)

        connection = sqlite3.connect("dataBase.db")
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM kisiler WHERE yas<30")
        sonuclar = cursor.fetchall()
        connection.close()

        connection = sqlite3.connect("dataBase.db")
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM kisiler WHERE yas > 30")
        sonuclar = cursor.fetchall()
        connection.close()

        # Tabloya ekle
        for satir in sonuclar:
            tablo.insert("", tk.END, values=satir)



def verileri_goster():
    for row in tablo.get_children():
        tablo.delete(row)

    connection = sqlite3.connect("dataBase.db")
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM kisiler")
    sonuclar = cursor.fetchall()
    connection.close()

    for satir in sonuclar:
        tablo.insert("",tk.END, values=satir)

window = tk.Tk()
window.title("Veritabanı Verileri")

#tablo oluştur
tablo = ttk.Treeview(window,columns=(
    "ID","İsim", "Soyisim", "Yaş"), show="headings")
tablo.heading("ID", text="ID")
tablo.heading("İsim", text="İsim")
tablo.heading("Soyisim", text="Soyisim")
tablo.heading("Yaş", text="Yaş")
tablo.pack(pady=10)

buton = tk.Button(window, text="Verileri Göster",command=verileri_goster)
buton.pack(pady=10)

filtreButonu = tk.Button(window, text="Filtrele", command=filtrele)
filtreButonu.pack(pady=10)
window.mainloop()
