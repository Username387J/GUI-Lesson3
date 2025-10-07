from tkinter import *
root=Tk()
root.geometry("250x250")
root.title("Scrollbar")

label=Label(root,text="Scrollbar")
label.pack()

scroll_bar= Scrollbar(root)
#Where the actual scrollbar is
scroll_bar.pack(side=RIGHT,fill=Y)

mylist = Listbox(root,yscrollcommand=scroll_bar.set)
mylist.pack()

for i in range (1,21):
    #i under it does nothing
    mylist.insert(i, "Hi " + str(i))
scroll_bar.config(command=mylist.yview)


root.mainloop()