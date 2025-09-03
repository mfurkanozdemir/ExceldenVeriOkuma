import tkinter as tk
from tkinter import ttk, filedialog
import pandas as pd

class VeriApp:
    def __init__(self, root):
        self.root = root
        root.title("Pandas + Tkinter Örneği")
        root.geometry("500x400")

        self.dosya_yolu = None
        self.df = None

        self.btn_ac = tk.Button(root, text="CSV Dosyası Seç", command=self.dosya_ac)
        self.btn_ac.pack(pady=10)

        self.lbl_bilgi = tk.Label(root, text="")
        self.lbl_bilgi.pack(pady=10)

        self.combo_sutun = ttk.Combobox(root, state="readonly")
        self.combo_sutun.pack(pady=10)

        self.ent_filtre = tk.Entry(root)
        self.ent_filtre.pack(pady=5)

        self.btn_filtre = tk.Button(root, text="Filtrele", command=self.filtrele)
        self.btn_filtre.pack(pady=5)

        self.lbl_sonuc = tk.Label(root, text="", justify="left")
        self.lbl_sonuc.pack(pady=10)

    def dosya_ac(self):
        self.dosya_yolu = filedialog.askopenfilename(filetypes=[("CSV dosyaları", "*.csv")])
        if self.dosya_yolu:
            self.df = pd.read_csv(self.dosya_yolu)
            self.lbl_bilgi.config(text=f"Satır sayısı: {len(self.df)}\nSütun sayısı: {len(self.df.columns)}")
            self.combo_sutun['values'] = list(self.df.columns)
            self.combo_sutun.current(0)

    def filtrele(self):
        if self.df is None:
            self.lbl_sonuc.config(text="Önce dosya seçmelisiniz.")
            return

        sutun = self.combo_sutun.get()
        filtre_degeri = self.ent_filtre.get()

        if filtre_degeri == "":
            self.lbl_sonuc.config(text="Lütfen filtre değeri girin.")
            return

        # Basit filtre: seçilen sütundaki değeri filtre_degeri ile eşit olan satırlar
        filtreli_df = self.df[self.df[sutun].astype(str) == filtre_degeri]

        if filtreli_df.empty:
            self.lbl_sonuc.config(text="Filtreye uyan veri bulunamadı.")
        else:
            # İlk 5 satırı gösteriyoruz
            self.lbl_sonuc.config(text=filtreli_df.head().to_string())

if __name__ == "__main__":
    root = tk.Tk()
    app = VeriApp(root)
    root.mainloop()
