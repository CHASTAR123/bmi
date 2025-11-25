from tkinter import *
from tkinter.ttk import *

screen = Tk()
screen.title('BMI')
screen.geometry('600x800')
screen.config(background='cyan')

Label(screen,text= 'BMI caluclator', font= 'Arial 20 bold', background= 'yellow').pack(pady = 10)
Label(screen,text= 'Enter weight', font= 'Arial 12 bold',background= 'cyan').pack(pady = 10, anchor = NW, padx = 50)

weight =Entry(screen,takefocus=1, font = 'Arial 15')
weight.place(x= 200, y = 60)
select_weight = StringVar(screen)
select_weight.set('Choose an option')
units = ['kg','g','pound']
weight_option = OptionMenu(screen,select_weight ,*units)
weight_option.place(x = 450, y = 60)

height = Combobox(screen,values= units)
height.set('Select the unit')
height.place(x= 450, y = 90)

screen.mainloop()