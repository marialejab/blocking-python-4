import tkinker as tk #mengimport module tkinter
from tkinter import ttk 
from tkinter.messagebox import showinfo

#init 
window = tk.Tk() 
window.configure(bg="white")
window.geometry ("300x200")
window.resizable(False,False)
window.title("Sapa")

NAMA_DEPAN = tk.SringVar()
NAMA_BELAKANG = tk.StringVar()

def tombol_click():

def tombol_click():
    pesan=f"Hello {NAMA_DEPAN.get()} {NAMA_BELAKANG.get()}, Have nice day"
    showinfo(title="Hi",message=pesan)

    
    input_france = ttk,Frase(window)
    input_frame.pack(padx=10, fil='x', expand=True)



    nama_depan_label = ttk.Label(input_frame, text="Nama Depan:") 
    nama_depan_.pack(padx=10, fill="x", expand=True)

    nama_depan_entry = ttk.Entry(input_frame, text="Nama Belakang:")
    nama_depan_entry.pack(padx=10, fil="x", expand=True)

    nama_belakang_label = ttk.Label(input_frame,textvariable=NAMA_BELAKANG)
    nama_belakang_label.pack(padx=10, fill="x", expand=True)

    nama_belakang_entry = ttk.Entry(input_frame,textvariable=NAMA_BELAKANG)
    nama_belakang_entry.pack(padx=10, fill="x", comand=tombol_click)

    tombol = ttk.Button(input_frame,text="sapa!", command=tombol_click)


    window.mainloop()