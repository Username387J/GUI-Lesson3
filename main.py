from tkinter import *
root=Tk()
root.geometry("300x300")
root.title("Lesson3")

#w = Label(thing that == tk(),then text that works as title and then font= "whatever" and then pack)
#pack puts it in centre of screen, place makes it in a specific place with (x= .., y= ...)

w=Label(root,text="Chocos and Ice Cream", font = "50")
w.pack()


topframe = Frame(root)
topframe.pack()
#1 button left
b1_button = Button(topframe, text="Choco", fg="green", bg= "yellow")
b1_button.pack(side=LEFT,padx=5)
#2 button left
b2_button = Button(topframe, text="Mint", fg="red", bg="black")
b2_button.pack(side=LEFT,padx=5)
#3 button left
b3_button = Button(topframe, text="Dark", fg = "blue", bg="Red")
b3_button.pack(side=LEFT,padx=5)

bottomframe = Frame(root)
bottomframe.pack()
#1 button down
b4_button = Button(bottomframe, text="Stawberry", fg="orange", bg= "Blue")
b4_button.pack(side=BOTTOM,padx=5)
#2 button down
b5_button = Button(bottomframe,text ="Banana", fg="Blue", bg = "Green")
b5_button.pack(side=BOTTOM,padx=5)
#3 button down
b6_button = Button(bottomframe, text="Vanilla", fg="Black", bg="Yellow")
b6_button.pack(side=BOTTOM,padx=5)



root.mainloop()