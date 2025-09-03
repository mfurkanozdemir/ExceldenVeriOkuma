import tkinter as tk
from tkinter import ttk, filedialog
import pandas as pd

class dataApp:
    def __init__(self,window):
        self.window = window
        window.title("Pandas+Tkinter")
        #window.geometry("500*400")

        self.file_path = None
        self.df = None

        self.btn_opn = tk.Button(window,text="CSV Dosyasını Seç",command=self.button_open)
        self.btn_opn.pack(pady=10)

        self.lbl_info = tk.Label(window, text="")
        self.lbl_info.pack(pady=10)

        self.combo_sutun = ttk.Combobox(window,state="readonly")
        self.combo_sutun.pack(pady=20)

        self.ent_filtre = tk.Entry(window)
        self.ent_filtre.pack(pady=5)

        self.btn_fltr = tk.Button(window,text="Filtrele", command=self.button_filtre)
        self.btn_fltr.pack(pady=5)

        self.lbl_rslt = tk.Label(window,text="", justify="left")
        self.lbl_rslt.pack(pady=10)


    def button_open(self):
        self.file_path = filedialog.askopenfilename(filetypes=[("CSV dosyaları","*.csv")])
        if self.file_path:
            self.df = pd.read_csv(self.file_path)
            self.lbl_info.config(text=f"Satır sayısı: {len(self.df)}\n"
            f"Sütun Sayısı: {len(self.df.columns)}")
            self.combo_sutun['values'] = list(self.df.columns)
            self.combo_sutun.current(0)

    def button_filtre(self):
        if self.df is None:
            self.lbl_rslt.config(text="Önce dosya seçmelisiniz")
            return

        sütun = self.combo_sutun.get()
        filtre_degeri = self.ent_filtre.get()

        if filtre_degeri == "":
            self.lbl_rslt.config(text="Lütfen filtre degerini girin.")
            return
        filtreli_df = self.df[self.df[sütun].astype(str) == filtre_degeri]

        if filtreli_df.empty:
            self.lbl_rslt(text="Filtreye uygun veri bulunamadı")
        else:
            self.lbl_rslt.config(text=filtreli_df.head().to_string())

pen = tk.Tk()
app = dataApp(pen)
pen.mainloop()