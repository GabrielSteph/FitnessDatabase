import sqlite3
from datetime import date
import tkinter

class Graph(tkinter.Frame):
    def __init__(self,dataList,master=None,):
        super().__init__(master)
        self.pack()
        self.cv = tkinter.Canvas(self, width=800, height=600)
        self.cv.pack()
        punkte = []
        checker = 10
        for i in dataList:
            checker= checker + 10
            punkte.append(checker)
            punkte.append(550-int(i[2]*30))
        print(punkte)
        self.cv.create_line(*punkte, width=3)






# Hier beginnt der Code für die Einbindung mit sqlite3 
con = sqlite3.connect("progress.db")
cursor = con.cursor()

try:
    cursor.execute("""CREATE TABLE Training (date TEXT, uebung TEXT, ausmasz INTEGER, intensitaet REAL)""")
except:
    pass

def add_training(uebung, ausmasz, intensitaet):
    cursor.execute("INSERT INTO training VALUES (?, ?, ?, ?)",(date.today().isoformat(), uebung, ausmasz, intensitaet))
    con.commit()

ueb=input("Übung: ")
ausm = input("Ausmaß: ")
intens = input("Intensität: ")

add_training(ueb,ausm,intens)

cursor.execute("SELECT uebung, date, intensitaet FROM Training")


#Hier wird der Graph aufgerufen, der den Trainingserfolg darstellt.
new_graph = Graph(cursor.fetchall())


con.close()
new_graph.mainloop()
