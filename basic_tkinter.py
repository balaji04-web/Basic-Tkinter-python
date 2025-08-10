# from tkinter import *
# from tkinter.font import Font
# from tkinter import messagebox

# def submit():
#     btsub = Label(win,text="Submitted",font=myfont)
#     btsub.pack()
#     messagebox.showinfo("Message","Submitted")


# win = Tk()
# win.geometry("500x500")
# myfont = Font(family="times",size=15,weight="bold")
# sub = Button(win,text="Submit",bg="green",padx=5,pady=5,activebackground="black",activeforeground="white",font=myfont,command=submit)
# sub.pack(fill=Y,expand='true')
# win.mainloop()

# from tkinter import *
# from tkinter import font

# def getdata():
#     data = txtname.get()
#     txtname.delete(0,END)
#     l = Label(win,text=data)
#     l.pack()

# win = Tk()
# win.title("Entry")
# win.geometry("500x500")
# txtname = Entry(win,width=30,font=("times",20),bg="green",fg="WHITE",
#                 selectbackground="YELLOW")
# btn = Button(win,text="SUBMIT",command=getdata)
# btn.pack()
# txtname.pack()
# win.mainloop()

# from tkinter import *
# from tkinter import messagebox

# win = Tk()
# win.geometry("500x500")
# def submit():
#     if c1.get()==1:
#         val = ch1.cget("text")
#         #val1 = c1.get()
#         messagebox.showinfo("checkbox",val)
        
#     if c2.get()==1:
#         val = ch2.cget("text")
#         #val2 = c2.get()
#         messagebox.showinfo("checkbox",val)
        
#     if c2.get()==0 and c1.get()==0:
#         messagebox.showinfo("warning!!!","choose any option")
        
# def clear():
#     ch1.deselect()
#     ch2.deselect()
#     messagebox.showinfo("Clear Message","Cleared All Options")

# c1 = IntVar()
# c2 = IntVar()

# ch1 = Checkbutton(win,text="BALAJI",variable=c1,onvalue=1,offvalue=0)
# ch2 = Checkbutton(win,text="VICKY",variable=c2,onvalue=1,offvalue=0)
# sub = Button(win,text="SUBMIT",bg="green",command=submit)
# sub.pack(fill=X)
# clr = Button(win,text="CLEAR",bg="red",command=clear)
# clr.pack(fill=X)
# ch1.pack()
# ch2.pack()
# win.mainloop()

# from tkinter import*
# from tkinter import messagebox

# win =  Tk()
# win.geometry("500x500")

# def submit():
#     val = gender.get()
#     if val == 1:
#         num = rb1.cget("text")
        
#     if val == 2:
#         num = rb2.cget("text")
        
#     if val == 3:
#         num = rb3.cget("text")
        
#     messagebox.showinfo("ANSWER",num)
    
# def clear():
#     rb1.deselect()
#     rb2.deselect()
#     rb3.deselect()
    
#     messagebox.showinfo("Answer","Cleared all Option")
    

# gender = IntVar()

# l = Label(win,text="Radio",bg="grey",fg="white")
# l.pack(fill=X)
# rb1 = Radiobutton(win,text="Male",variable=gender,value=1,state="active")
# rb2 = Radiobutton(win,text="Female",variable=gender,value=2,state="normal")
# rb3 = Radiobutton(win,text="Other",variable=gender,value=3,state="disabled")
# rb1.pack()
# rb2.pack()
# rb3.pack()
# sub = Button(win,text="SUBMIT",bg="green",command=submit)
# sub.pack()
# clr = Button(win,text="CLEAR",bg="red")
# clr.pack()
# win.mainloop() 

# from tkinter import*
# from tkinter import ttk
# from tkinter import messagebox

# win = Tk()
# win.geometry("500x500")

# def comboclick(event):
#     data = cb.get()
#     messagebox.showinfo("Message",data)

# cb = ttk.Combobox(win,width=30)
# cb['values']=("C","C++","Java","Python")
# cb.current(2)
# cb.bind("<<ComboboxSelected>>",comboclick)
# cb.pack()

# win.mainloop()

# from tkinter import *

# win = Tk()
# win.geometry("500x500")
# win.title("GRID")

# lbl = Label(win,text="REGISTERATION",font=("times",15,"bold"),fg="green",pady=10)
# lbl.grid(row=0,column=7)

# txt1 = Label(win,text="NAME",pady=10)
# txt1.grid(row=1,column=0)
# txtbox1 = Entry(win,font=("times",10,"bold"))
# txtbox1.grid(row=1,column=1)

# txt2 = Label(win,text="REG.NO",padx=10)
# txt2.grid(row=2,column=0)
# txtbox2 = Entry(win,font=("times",10,"bold"))
# txtbox2.grid(row=2,column=1)

# btn1 = Button(win,text="SUBMIT",font=("times",15,"bold"),bg="green",fg="white",activebackground="black",pady=10)
# btn1.grid(row=3,column=1,sticky=W)

# btn2 = Button(win,text="RESET",font=("times",15,"bold"),bg="red",fg="white",pady=10)
# btn2.grid(row=3,column=2,sticky=E)

# win.mainloop()

# from tkinter import *

# win = Tk()
# win.geometry("800x400")

# frame1 = Frame(win,highlightbackground="black",highlightthickness=2,padx=20,pady=20)
# frame1.grid(row=0,column=0,padx=50,pady=50)

# lbl = Label(frame1,text="REGISTERATION",font=("times",15,"bold"),fg="green",pady=10)
# lbl.grid(columnspan=2)

# txt1 = Label(frame1,text="Name",font=("times",15,"bold"),pady=10)
# txt1.grid(row=1,column=0)

# txtbox1 = Entry(frame1,font=("times",15,"bold"))
# txtbox1.grid(row=1,column=1)

# txt2 = Label(frame1,text="Mail",font=("times",15,"bold"),pady=10)
# txt2.grid(row=2,column=0)

# txtbox2 = Entry(frame1,font=("times",15,"bold"))
# txtbox2.grid(row=2,column=1)

# txt3 = Label(frame1,text="Address",font=("times",15,"bold"),pady=10)
# txt3.grid(row=3,column=0)

# txtbox3 = Entry(frame1,font=("times",15,"bold"))
# txtbox3.grid(row=3,column=1)

# btnsub = Button(frame1,text="Submit",bg="green",fg="white",width=5,padx=20,pady=5,font=("times",15,"bold"))
# btnsub.grid(row=4,column=1,sticky=E)

# btnclr = Button(frame1,text="Clear",bg="Red",fg="white",width=5,padx=20,pady=5,font=("times",15,"bold"))
# btnclr.grid(row=4,column=1,sticky=W)

# frame2 = Frame(win,highlightbackground="black",highlightthickness=2,width=100,padx=20,pady=20)
# frame2.grid(row=0,column=1,padx=20,pady=20)

# lbl = Label(frame2,text="LOGIN",font=("times",15,"bold"),fg="green",pady=10)
# lbl.grid(columnspan=2)

# txt1 = Label(frame2,text="Name",font=("times",15,"bold"),pady=10)
# txt1.grid(row=1,column=0)

# txtbox1 = Entry(frame2,font=("times",15,"bold"))
# txtbox1.grid(row=1,column=1)

# txt2 = Label(frame2,text="Mail",font=("times",15,"bold"),pady=10)
# txt2.grid(row=2,column=0)

# txtbox2 = Entry(frame2,font=("times",15,"bold"))
# txtbox2.grid(row=2,column=1)

# btnsub = Button(frame2,text="Login",bg="green",fg="white",width=5,padx=20,pady=5,font=("times",15,"bold"))
# btnsub.grid(row=4,column=1,sticky=E)

# btnclr = Button(frame2,text="Clear",bg="Red",fg="white",width=5,padx=20,pady=5,font=("times",15,"bold"))
# btnclr.grid(row=4,column=1,sticky=W)


# win.mainloop()

# from tkinter import *
# from tkinter import messagebox

# win = Tk()
# win.geometry("500x500")
# win.title("MESSAGE BOX")

# def btn():
#     messagebox.askyesnocancel("Show Info","Show Info")

# btn = Button(win,text="Clicked",font=("times",15,"bold"),fg="white",bg="green",command=btn)
# btn.pack()

# win.mainloop()

#-------------------------IMPORTANT TOPIC-----------------------------

# from tkinter import *
# from tkinter import messagebox

# win = Tk()
# win.geometry("500x700")
# win.title("List Box")

# def submit():
#     data = txtbox.get()
#     lstbox.insert(END,data)
#     txtbox.delete(0,END)
    
# def select():
#     data = txtbox.get()
#     messagebox.showinfo("Data",data)
    
# def lstbind(event):
#     id = lstbox.curselection()
#     data = lstbox.get(id)
#     mvar.set(data)
    
# def update():
#     if (txtbox.get() != ""):
#         uid = lstbox.index(ANCHOR)
#         udata = txtbox.get()
#         lstbox.delete(ANCHOR)
#         lstbox.insert(uid,udata)
#         txtbox.delete(0,END)
#     else:
#         messagebox.showwarning("Warning","Please Select any option")
        
# def delete():
#     if (txtbox.get() != ""):
#         lstbox.delete(ANCHOR)
#         txtbox.delete(0,END)
#     else:
#         messagebox.showwarning("Warning","Please Select Any Option")
        
# def delete_all():
#     lstbox.delete(0,END)
#     for item in reversed(lstbox.curselection()):
#         lstbox.delete(item)
#         txtbox.delete(0,END)
        
# myframe = Frame(win)
# myframe.pack()

# YScrollbar = Scrollbar(myframe,orient=VERTICAL)
# XScrollbar = Scrollbar(myframe,orient=HORIZONTAL)

# YScrollbar.pack(side="right",fill=Y)
# XScrollbar.pack(side="bottom",fill=X)
       
# mvar = StringVar()

# txtbox = Entry(myframe,width=30,textvariable=mvar)
# txtbox.pack(pady=10)

# lstbox = Listbox(myframe,width=30,height=15,selectmode=EXTENDED,yscrollcommand=YScrollbar.set,
#                  xscrollcommand=XScrollbar.set)
# lstbox.pack(pady=10)

# YScrollbar.config(command=lstbox.yview)
# XScrollbar.config(command=lstbox.xview)

# for i in range(5):
#     lstbox.insert(END,"JAVA")
#     lstbox.insert(END,"PYTHON")
#     lstbox.insert(END,"C")
#     lstbox.insert(END,"C++")
#     lstbox.insert(END,"--------------------------------------------------------------")


# lstbox.bind("<<ListboxSelect>>",lstbind)

# btnsub = Button(win,text="Submit",padx=20,pady=10,bg="green",fg="white",width=10,
#                 activebackground="red",font=("times",15,"bold"),command=submit)
# btnsub.pack(pady=2)

# btnsel = Button(win,text="Select",padx=20,pady=10,bg="green",fg="white",width=10,
#                 activebackground="red",font=("times",15,"bold"),command=select)
# btnsel.pack(pady=2)

# btnupd = Button(win,text="Update",padx=20,pady=10,bg="green",fg="white",width=10,
#                 activebackground="red",font=("times",15,"bold"),command=update)
# btnupd.pack(pady=2)

# btndel = Button(win,text="Delete",padx=20,pady=10,bg="green",fg="white",width=10,
#                 activebackground="red",font=("times",15,"bold"),command=delete)
# btndel.pack(pady=2)

# btndelal = Button(win,text="Delete All",padx=20,pady=10,bg="green",fg="white",width=10,
#                 activebackground="red",font=("times",15,"bold"),command=delete_all)
# btndelal.pack(pady=2)

# win.mainloop()

# #-------------------------IMPORTANT TOPIC-----------------------------

# from tkinter import *

# win = Tk()
# win.geometry("500x500")
# win.title("Scroll bar")

# myframe = Frame(win)
# myframe.pack()

# YScrollbar = Scrollbar(myframe,orient=VERTICAL)
# XScrollbar = Scrollbar(myframe,orient=HORIZONTAL)
# XScrollbar.pack(side="bottom",fill=X)
# YScrollbar.pack(side="right",fill=Y)

# txtbox = Text(myframe,height=500,width=500,yscrollcommand=YScrollbar.set,xscrollcommand=XScrollbar.set,
#               wrap="none")

# YScrollbar.config(command=txtbox.yview)
# XScrollbar.config(command=txtbox.xview)
# for i in range(50):
#     txtbox.insert(END,"BALAJI IS THE WORLD'S BEST PROGRAMMER\n")

# txtbox.pack()

# win.mainloop()

# from tkinter import *

# win = Tk()
# win.geometry("500x500")

# menubar = Menu(win)

# def new():
#     filewin = Toplevel(win)
#     filewin.geometry("250x250")
#     filewin.title("New")
#     lbl = Label(filewin,text="NEW",font=("times",15,"bold"),fg="green")
#     lbl.pack()
#     btn = Button(filewin,text="CLOSE",font=("times",15,"bold"),fg="green",command=filewin.destroy)
#     btn.pack()

# filemenu = Menu(menubar,tearoff=0)
# filemenu.add_command(label="New",command=new)
# filemenu.add_command(label="Open")
# filemenu.add_separator()
# filemenu.add_command(label="Save")
# filemenu.add_command(label="Save as")
# filemenu.add_separator()
# filemenu.add_command(label="Close")
# filemenu.add_separator()
# filemenu.add_command(label="Exit",command=win.destroy)
# menubar.add_cascade(label="File",menu=filemenu)

# editmenu = Menu(menubar,tearoff=0)
# editmenu.add_command(label="Cut")
# editmenu.add_command(label="Copy")
# editmenu.add_command(label="Paste")
# editmenu.add_separator()
# editmenu.add_command(label="Redo")
# editmenu.add_command(label="Undo")
# editmenu.add_separator()
# editmenu.add_command(label="Exit")
# menubar.add_cascade(label="Edit",menu=editmenu)

# win.config(menu=menubar)

# win.mainloop()

# from tkinter import *

# win = Tk()

# win.title("Center Screen")
# w = 500
# h = 500
# sw = win.winfo_screenwidth()
# sh = win.winfo_screenheight()
# x = (sw/2)-(w/2)
# y = (sh/2)-(h/2)
# win.geometry("%dx%d+%d+%d"%(w,h,x,y))
# win.mainloop()

# from tkinter import *
# from tkcalendar import *
# from tkinter import messagebox

# win = Tk()

# win.title("Date Picker")
# w = 250
# h = 250
# sw = win.winfo_screenwidth()
# sh = win.winfo_screenheight()
# x = (sw/2)-(w/2)
# y = (sh/2)-(h/2)
# win.geometry("%dx%d+%d+%d"%(w,h,x,y))

# def datepicker():
#     top = Toplevel(win)
#     top.title("Calendar")
#     top.geometry("400x400")
    
#     def mycalendar():
#         lbl.config(text=cal.get_date())
#         messagebox.showinfo("Date",cal.get_date())
        
#     cal = Calendar(top,selectmode="day",year=2005,month=3,day=4,date_pattern="dd/MM/yyyy")
#     cal.pack(fill=BOTH,expand=True)
#     sub = Button(top,text="Submit",fg="white",bg="green",activebackground="red",
#              activeforeground="black",font=("times",15,"bold"),command=mycalendar)
#     sub.pack(pady=20)
#     lbl = Label(top,text="",font=("times",15,"bold"))
#     lbl.pack(pady=10)
    
# def dateentry():
#     top = Toplevel()
#     top.geometry("300x300")
    
#     def dateentry():
#         lbl.config(text=dentry.get_date())
#         messagebox.showinfo("Date Picked",dentry.get_date())
        
#     dentry = DateEntry(top,borderwidth=2)
#     dentry.pack()
#     dsub = Button(top,text="Submit",fg="white",bg="green",activebackground="red",
#              activeforeground="black",font=("times",15,"bold"),command=dateentry)
#     dsub.pack(pady=20)
#     lbl = Label(top,text="",font=("times",15,"bold"))
#     lbl.pack(pady=10)

# cal = Button(win,text="Calendar",fg="white",bg="green",activebackground="red",
#              activeforeground="black",font=("times",15,"bold"),command=datepicker)
# cal.pack(pady=20)

# dentry = Button(win,text="DateEntry",fg="white",bg="green",activebackground="red",
#              activeforeground="black",font=("times",15,"bold"),command=dateentry)
# dentry.pack(pady=20)

# win.mainloop()

# from tkinter import *
# from tkinter import colorchooser

# win = Tk()

# w = 250
# h = 250
# sw = win.winfo_screenwidth()
# sh = win.winfo_screenheight()
# x = (sw/2)-(w/2)
# y = (sh/2)-(h/2)

# topwindow=[]

# def colorchoose():
#     col = colorchooser.askcolor()[1]
#     top = Toplevel()
#     top.geometry("100x100")
#     topwindow.append(top)
#     top.config(bg=col)
#     win.config(bg=col)
#     lbl.config(text=col)
#     top.mainloop()
    
# def close():
#     for i in range(len(topwindow)):
#         top=topwindow[i]
#         top.destroy()

# lbl = Label(win,text="")
# lbl.pack()

# btnchoose = Button(win,text="Color Picker",fg="white",bg="green",activebackground="red",
#              activeforeground="black",font=("times",15,"bold"),command=colorchoose)
# btnchoose.pack(pady=20)

# btnclose = Button(win,text="Close",fg="black",bg="red",activebackground="red",
#              activeforeground="black",font=("times",15,"bold"),command=close)
# btnclose.pack(pady=20)

# win.geometry("%dx%d+%d+%d"%(w,h,x,y))
# win.mainloop()

# from tkinter import *

# win = Tk()

# def center(height,width,title):
#     w = width
#     h = height
#     sw = win.winfo_screenwidth()
#     sh = win.winfo_screenheight()
#     x = (sw/2)-(w/2)
#     y = (sh/2)-(h/2)
#     win.geometry("%dx%d+%d+%d" % (w,h,x,y))
    
    
# from tkinter import *
# from tkinter import ttk
# import time

# win = Tk()
# win.title("Progress Bar")
# win.geometry("350x250")

# def Start():
#     # for i in range(5):
#     #     progress['value']+=20
#     #     win.update_idletasks()
#     #     time.sleep(1)
#     progress.start(2)
    
# def Stop():
#     progress.stop()

# progress = ttk.Progressbar(win,orient=HORIZONTAL,length=300)
# progress.pack(pady=40)

# start = Button(win,text="Start",fg="white",bg="blue",font=("times",15,"bold"),command=Start)
# start.pack(pady=20)

# stop = Button(win,text="Stop",fg="white",bg="red",font=("times",15,"bold"),command=Stop)
# stop.pack(pady=10)

# win.mainloop()

# from Center_Screen import *
# from tkinter import filedialog
# from PIL import Image,ImageTk
# import os

# center(750,750,"File Dialog")

# def fileopen():
#     global myimage
#     filename = filedialog.askopenfilename(initialdir="C:/",title="Select File",filetypes=(("PNG Files","*.PNG"),
#                 ("JPG Files","*.JPG"),("JPEG Files","*.JPEG"),("All Files","*.*")))
    
#     mylabel = Label(win,text=filename)
#     mylabel.pack(pady=20)
    
#     image = Image.open(filename)
#     resized = image.resize((250,300))
#     myimage = ImageTk.PhotoImage(resized)
    
#     imglabel = Label(win,image=myimage,height=250,width=300)
#     imglabel.pack(pady=20)
    
#     data = os.path.split(filename)
#     out = data[0]
#     out1 = data[1]
    
#     #data[0] = path name
#     #data[1] = file name
    
#     mylabel1 = Label(win,text=out)
#     mylabel1.pack(pady=20)
    
#     mylabel2 = Label(win,text=out1)
#     mylabel2.pack(pady=20)
    

    
    

# btnfile = Button(win,text="Open File",fg="white",bg="blue",
#                  font=("times",15,"bold"),command=fileopen)
# btnfile.pack(pady=40)

# win.mainloop()

# from Center_Screen import *
# from tkinter import messagebox

# center(300,300,"Spin Box")

# lbl = Label(win,text="SPIN BOX",fg="white",bg="green",font=("times",15,"bold"))
# lbl.pack()

# def start():
#     data = myspin.get()
#     messagebox.showinfo("SPIN BOX",data)
#     lbl1.config(text=data)
    
# datas = ("Vicky","Balaji","Samritha","Chrisly","Indhu")

# myspin = Spinbox(win,values=datas,width=20,font=("times",15,"bold"))
# myspin.pack(pady=20)

# # myspin = Spinbox(win,from_=1,to=10,width=20,font=("times",15,"bold"))
# # myspin.pack(pady=20)

# btn = Button(win,text="START",fg="white",bg="blue",font=("times",15,"bold"),command=start)
# btn.pack(pady=10)

# lbl1 = Label(win,text="",fg="blue",font=("times",15,"bold"))
# lbl1.pack()

# win.mainloop()

# from tkinter import *
# from tkinter import ttk
# from tkinter import messagebox

# win = Tk()
# win.title("Tree View")
# win.geometry("900x500")

# global sno
# sno =1

# def add():
#     if txt.get()!="" and txt1.get()!="" and txt2.get()!="" and txt3.get()!="":
#         global sno
#         myTree.insert("",index="end",iid=sno,values=(sno,txt.get(),txt1.get(),txt2.get(),txt3.get()))
#         txt.delete(0,END)
#         txt1.delete(0,END)
#         txt2.delete(0,END)
#         txt3.delete(0,END)
#         sno+=1
        
#     else:
#         messagebox.showinfo("ALERT","ENTER ANY DETAILS")

# def select():
#     selected = myTree.focus()
#     values = myTree.item(selected,'values')
#     txt.delete(0,END)
#     txt1.delete(0,END)
#     txt2.delete(0,END)
#     txt3.delete(0,END)
#     txt.insert(0,values[1])
#     txt1.insert(0,values[2])
#     txt2.insert(0,values[3])
#     txt3.insert(0,values[4])
#     #messagebox.showinfo("ALERT",values)

# def update():
#     if txt.get()!="" and txt1.get()!="" and txt2.get()!="" and txt3.get()!="":
#         no = myTree.focus()[0]
#         selected = myTree.focus()
#         myTree.item(selected,values=(no,txt.get(),txt1.get(),txt2.get(),txt3.get()))
#         txt.delete(0,END)
#         txt1.delete(0,END)
#         txt2.delete(0,END)
#         txt3.delete(0,END)
        
#     else:
#         messagebox.showinfo("ALERT","ENTER ANY DETAILS")
        

# def delete():
#     record = myTree.selection()[0]
#     myTree.delete(record)
#     txt.delete(0,END)
#     txt1.delete(0,END)
#     txt2.delete(0,END)
#     txt3.delete(0,END)
    

# def deletemany():
#     #Shift+mousepad Click
#     record = myTree.selection()
#     for data in record:
#         myTree.delete(data)

# def deleteall():
#     for record in myTree.get_children():
#         myTree.delete(record)

# myFrame = Frame(win)
# myFrame.pack()

# lbl = Label(myFrame,text="Name",font=("times",15,"bold"),pady=5)
# lbl.grid(row=1,column=0,sticky=E)

# txt = Entry(myFrame,font=("times",15))
# txt.grid(row=1,column=1,sticky=E)

# lbl1 = Label(myFrame,text="Address",font=("times",15,"bold"),pady=5)
# lbl1.grid(row=2,column=0,sticky=E)

# txt1 = Entry(myFrame,font=("times",15))
# txt1.grid(row=2,column=1,sticky=E)

# lbl2 = Label(myFrame,text="Contact",font=("times",15,"bold"),pady=5)
# lbl2.grid(row=3,column=0,sticky=E)

# txt2 = Entry(myFrame,font=("times",15))
# txt2.grid(row=3,column=1,sticky=E)

# lbl3 = Label(myFrame,text="Mail",font=("times",15,"bold"),pady=5)
# lbl3.grid(row=4,column=0,sticky=E)

# txt3 = Entry(myFrame,font=("times",15))
# txt3.grid(row=4,column=1,sticky=E)

# btnFrame = Frame(win)
# btnFrame.pack()

# btn = Button(btnFrame,text="Add Record",fg="white",bg="blue",font=("times",15,"bold"),command=add)
# btn.grid(row=1,column=0,pady=10,padx=5)

# btn1 = Button(btnFrame,text="Select Record",fg="white",bg="blue",font=("times",15,"bold"),command=select)
# btn1.grid(row=1,column=1,pady=10,padx=5)

# btn2 = Button(btnFrame,text="Update Record",fg="white",bg="blue",font=("times",15,"bold"),command=update)
# btn2.grid(row=1,column=2,pady=10,padx=5)

# btn3 = Button(btnFrame,text="Delete Record",fg="white",bg="blue",font=("times",15,"bold"),command=delete)
# btn3.grid(row=1,column=3,pady=10,padx=5)

# btn4 = Button(btnFrame,text="Delete Many",fg="white",bg="blue",font=("times",15,"bold"),command=deletemany)
# btn4.grid(row=1,column=4,pady=10,padx=5)

# btn5 = Button(btnFrame,text="Delete ALL",fg="white",bg="blue",font=("times",15,"bold"),command=deleteall)
# btn5.grid(row=1,column=5,pady=10,padx=5)

# myTree=ttk.Treeview(win)
# myTree['columns']=('Sno','Name','Address','Contact','Mail')

# myTree.column('#0',width=0,stretch=NO)
# myTree.column('#1',width=50)
# myTree.column('#2',width=80)
# myTree.column('#3',width=80)
# myTree.column('#4',width=80)
# myTree.column('#5',width=80)

# myTree.heading('#0',text="")
# myTree.heading('#1',text="S.NO")
# myTree.heading('#2',text="NAME")
# myTree.heading('#3',text="ADDRESS")
# myTree.heading('#4',text="CONTACT")
# myTree.heading('#5',text="MAIL")

# data=[
#     ['BALAJI','9/12 A Chidambaran Street Palladam',7598962402,'balaji@gmail.com'],
#     ['VICKY','9/12 A Chidambaran Street Palladam',8675554032,'vicky@gmail.com'],
#     ['BALAJI M','9/12 A Chidambaran Street Palladam',7598962402,'balaji@gmail.com'],
#     ['VICKY M','9/12 A Chidambaran Street Palladam',8675554032,'vicky@gmail.com']
# ]

# for datas in data:
#     myTree.insert("",index="end",iid=sno,values=(sno,datas[0],datas[1],datas[2],datas[3])) 
#     sno+=1



# #myTree.insert("",index=0,values=(1,'BALAJI','9/12 A Chidambaran Street Palladam',7598962402,'balaji@gmail.com'))

# def myBind(event):
#     select()
    
# myTree.bind("<ButtonRelease-1>",myBind)    
    
# myTree.pack(fill=X)
# win.mainloop()

# from Center_Screen import *
# from tkinter import messagebox

# center(300,300,"Spin Box")

# lbl = Label(win,text="SPIN BOX",fg="white",bg="green",font=("times",15,"bold"))
# lbl.pack()

# def start():
#     data = myspin.get()
#     messagebox.showinfo("SPIN BOX",data)
#     lbl1.config(text=data)
    
# datas = ("Vicky","Balaji","Samritha","Chrisly","Indhu")

# myspin = Spinbox(win,values=datas,width=20,font=("times",15,"bold"))
# myspin.pack(pady=20)

# # myspin = Spinbox(win,from_=1,to=10,width=20,font=("times",15,"bold"))
# # myspin.pack(pady=20)

# btn = Button(win,text="START",fg="white",bg="blue",font=("times",15,"bold"),command=start)
# btn.pack(pady=10)

# lbl1 = Label(win,text="",fg="blue",font=("times",15,"bold"))
# lbl1.pack()

# win.mainloop()

# import os
# import pandas as pd
# import csv
# from Center_Screen import *
# from tkinter import ttk,messagebox,filedialog

# center(500,1000,"Import And Export Excel File")

# myExcelFrame = LabelFrame(win,text="Import Excel")
# myExcelFrame.pack(fill='both',expand=True,padx=10,pady=30)

# myFrameBtn = LabelFrame(win,text="Open File Dialog")
# myFrameBtn.pack(fill=X,expand=True,padx=10)

# lbl = Label(myFrameBtn,text="No Files Has Been Selected",font=("times",15,"bold"),fg="blue")
# lbl.grid(row=0,column=0,padx=10,pady=10)

# def file_dialog():
#     filename = filedialog.askopenfilename(initialdir="C:/",title="Select A File",filetypes=(("xlsx Files","*.xlsx"),
#     ("Csv Files","*.csv"),("All Files","*.*")))
#     lbl['text']=filename
#     return None

# def load_Data():
#     file_path = lbl["text"]
    
#     try:
#         excel_filename = r"{}".format(file_path)
#         filename,fileextension = os.path.splitext(excel_filename)
#         if fileextension == ".xlsx":
#             df = pd.read_excel(excel_filename)
#         elif fileextension == ".csv":
#             df = pd.read_csv(excel_filename)
        
#     except ValueError:
#         messagebox.showerror("ALERT","THE FILE IS INVAILD")
#         return None
#     except FileNotFoundError:
#         messagebox.showerror("ALERT",f"No such file as {file_path}")
#         return None
    
#     myTreeView["column"] = list(df.columns)
#     myTreeView["show"] = "headings"
#     for column in myTreeView["column"]:
#         myTreeView.heading(column,text=column)
        
#     DataFrameRows = df.to_numpy().tolist()
#     for row in DataFrameRows:
#         myTreeView.insert("","end",values=row)
#     return None

# def export_file():
#     if len(myTreeView.get_children()) < 1:
#         messagebox.showinfo("NO DATA","THERE IS NO DATA AVAILABLE TO EXPORT")
#         return False
    
#     file = filedialog.asksaveasfilename(initialdir=os.getcwd,title="Save CSV",filetypes=(("CSV file","*.csv"),("All Files","*.*")))
    
#     with open(file,mode="w",newline="")as myfile:
#         exp_writer = csv.writer(myfile,delimiter="\t")
#         for i in myTreeView.get_children():
#             row = myTreeView.item(i)['values']
#             exp_writer.writerow(row)
            
#     messagebox.showinfo("ALERT","File Has Been Exported Successfully")

# myTreeView = ttk.Treeview(myExcelFrame)
# myTreeView.place(relheight=1,relwidth=1)

# YScrollbar = Scrollbar(myExcelFrame,orient=VERTICAL,command=myTreeView.yview)
# XScrollbar = Scrollbar(myExcelFrame,orient=HORIZONTAL,command=myTreeView.xview)

# myTreeView.config(xscrollcommand=XScrollbar,yscrollcommand=YScrollbar)

# YScrollbar.pack(side=RIGHT,fill=Y)
# XScrollbar.pack(side=BOTTOM,fill=X)


# btnBrowse = Button(myFrameBtn,text="Browse File",width=10,fg="white",bg="blue",font=("times",15,"bold"),
#                    command=file_dialog)
# btnBrowse.grid(row=1,column=0,padx=10,pady=20)

# btnImport = Button(myFrameBtn,text="Import",width=10,fg="white",bg="green",font=("times",15,"bold"),
#                    command=load_Data)
# btnImport.grid(row=1,column=1,padx=10,pady=20)

# btnExport = Button(myFrameBtn,text="Export",width=10,fg="white",bg="purple",font=("times",15,"bold"),
#                    command=export_file)
# btnExport.grid(row=1,column=2,padx=10,pady=20)

# win.mainloop()