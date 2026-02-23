import sqlite3
import tkinter as tk
from tkinter import ttk
from tkinter import *

printedlist=[]
verbinding = sqlite3.connect( "woordbestand.db"
)



def secondwindow():
    cursor = verbinding.cursor()
    klasding=entryint.get()+"%"
    parameter_query = (
        "SELECT ExportLeerlingenToolbox.naam, ExportLeerlingenToolbox.Voornaam,  ExportLeerlingenToolbox.klascode FROM ExportLeerlingenToolbox where ExportLeerlingenToolbox.Klascode like? ")

    cursor.execute(parameter_query,(klasding,))
    resultaten_met_parameter = cursor.fetchall()
    root = Tk()
    root.title("Scrollable Frame")
    root.geometry("400x400")

    canvas = Canvas(root)
    canvas.pack(side="left", fill="both", expand=True)

    scrollbar = Scrollbar(root, orient="vertical", command=canvas.yview)
    scrollbar.pack(side="right", fill="y")

    canvas.configure(yscrollcommand=scrollbar.set)
    scrollable_frame = Frame(canvas)

    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
    scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))

    for resultaat in resultaten_met_parameter:
        Label(scrollable_frame, text=resultaat, width=40).pack(pady=5)
    root.mainloop()
    cursor.close()
def thirdwindow():
    listbox.delete(0,tk.END)
    cursor = verbinding.cursor()
    klasding = entryint.get() + "%"
    parameter_query = (
        "SELECT ExportLeerlingenToolbox.naam, ExportLeerlingenToolbox.Voornaam,  ExportLeerlingenToolbox.klascode FROM ExportLeerlingenToolbox where ExportLeerlingenToolbox.Klascode like? ")

    cursor.execute(parameter_query, (klasding,))
    klas= cursor.fetchall()
    for leerling in klas:
        listbox.insert(tk.END, f"{leerling}")
    listbox.pack()
window = tk.Tk()
window.title("bonjour je m'apelle baguette")
window.geometry("400x400")
#title

titleLabel=ttk.Label(master=window,text="titel",font=" 34")
titleLabel.pack()
#input field
listbox = tk.Listbox(window,width=40,height=8)
inputframe = ttk.Frame(master = window)
entryint = tk.StringVar()
entry = ttk.Entry(master = inputframe, textvariable= entryint)
button = ttk.Button(master = inputframe, text="klaszoeker" , command= thirdwindow)
entry.pack(side = "right", pady=34, padx= 23)
button.pack(side = "left")
inputframe.pack(padx=12)
#run
window.mainloop()
