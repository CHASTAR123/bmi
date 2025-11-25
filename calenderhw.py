from tkinter import *
from tkinter.ttk import *
import calendar

screen = Tk()
screen.title('Calendar')
screen.geometry('600x800')
screen.config(background='cyan')

def showcal():
    data =int(enter.get())
    content =calendar.calendar(data)
    cal_label.delete('1.0',END)
    cal_label.insert(END, content)  
Label(screen,text='Calendar',background='black',foreground='yellow',relief=SUNKEN).pack(pady=20)
Label(screen,text='Enter the year',background='purple',foreground='red',relief=GROOVE).pack(pady=20)
enter =Entry(screen,takefocus=1)
enter.pack(pady=20)

Button(screen, text='Show Calendar',command=showcal).pack(pady=20)
# f = Frame(screen,Text)
cal_label = Text(screen, background='cyan',font=('Consolas 10 bold'))
cal_label.pack(pady=10, expand= True, fill = BOTH, padx = 10)

screen.mainloop()
