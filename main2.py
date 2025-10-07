from tkinter import *
root=Tk()
root.geometry("250x250")
root.title("Food item")

label=Label(root,text="Food item")
label.pack()

listbox= Listbox(root,height=10, width=15, bg="grey",activestyle='dotbox',font="Helvetica",fg="yellow")
listbox.insert(1,"Nachos")
listbox.insert(2,"Cake")
listbox.insert(3,"Choclate")
listbox.insert(4,"Ice Cream")
listbox.insert(5,"Cookies")
listbox.pack()


root.mainloop()