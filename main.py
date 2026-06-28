#!/bin/python3

import sqlite3
from datetime import date
import tkinter

class Graph(tkinter.Frame):
    def __init__(self,dataList,master=None,):
        super().__init__(master)
        
        self.pack()
        self.cv = tkinter.Canvas(self, width=800, height=600)
        self.cv.pack()
        
        punkte_Intens = []
        checker = 10
        for i in dataList:
            checker= checker + 15
            punkte_Intens.append(checker)
            punkte_Intens.append(550-int(i[2]*50))
        print(punkte_Intens)
        self.cv.create_line(*punkte_Intens, width=3)
        
        punkte_ausmasz = []
        check_ausm=10
        for i in dataList:
            check_ausm = check_ausm + 15
            punkte_ausmasz.append(check_ausm)
            punkte_ausmasz.append(550-int(4.5* i[3]))
        print(punkte_ausmasz)
        self.cv.create_line(*punkte_ausmasz, width=3, fill="green")
        
        offset = 15
        flipper = 0
        for i in dataList:
            offset=offset +15
            flipper += 1
            if (flipper%2 ==0):
                self.cv.create_text(offset,570,text=i[0])
            else:   
                self.cv.create_text(offset,580, text=i[0])


# Hier beginnt der Code für die Einbindung mit sqlite3 
con = sqlite3.connect("progress.db")
cursor = con.cursor()

try:
    cursor.execute("""CREATE TABLE Training (date TEXT, uebung TEXT, ausmasz INTEGER, intensitaet REAL)""")
except:
    pass

def add_training():
    ueb=input("Übung: ")
    ausm = input("Ausmaß: ")
    intens = float(input("Intensität: "))
    while intens<=0 or intens>10:
        intens=float(input("Bitte Intensität zwischen 0.1 und 10 eingeben. Andernfalls ist die Eingabe ungültig."))
    cursor.execute("INSERT INTO training VALUES (?, ?, ?, ?)",(date.today().isoformat(), ueb, ausm, intens))
    con.commit()


add_training()

cursor.execute("SELECT uebung, date, intensitaet, ausmasz FROM Training")

#Hier wird der Graph aufgerufen, der den Trainingserfolg darstellt.
new_graph = Graph(cursor.fetchall())


con.close()
new_graph.mainloop()
