from tkinter import *
from tkinter import ttk
from PIL import Image , ImageTk
from tkinter import messagebox
import os
from tkinter import filedialog
import csv

# Global variable for importCsv Function 
mydata=[]

class Attendance:
    def __init__(self,root):
        self.root = root
        self.root.geometry("1920x1080+0+0")
        self.root.title("Face Recognition System")

        #===========variables============#
        self.var_atten_id=StringVar()
        self.var_atten_roll=StringVar()
        self.var_atten_name=StringVar()
        self.var_atten_dep=StringVar()
        self.var_atten_time=StringVar()
        self.var_atten_date=StringVar()
        self.var_atten_attendance=StringVar()

        # header image  
        img=Image.open(r"D:\Face Recognition System\images\banner.jpg")
        img=img.resize((800,200),Image.Resampling.LANCZOS)
        self.photoimg=ImageTk.PhotoImage(img)

        f_lb1 = Label(self.root,image=self.photoimg)
        f_lb1.place(x=0,y=0,width=800,height=200)

        img1=Image.open(r"D:\Face Recognition System\images\banner.jpg")
        img1=img1.resize((800,200),Image.Resampling.LANCZOS)
        self.photoimg1=ImageTk.PhotoImage(img1)

        f_lb1 = Label(self.root,image=self.photoimg)
        f_lb1.place(x=800,y=0,width=800,height=200)

        img3 = Image.open(r"D:\Face Recognition System\images\bg3.jpeg")
        img3 = img3.resize((1500,710), Image.Resampling.LANCZOS)
        self.photoimg3=ImageTk.PhotoImage(img3)

        bg_img= Label(self.root, image=self.photoimg3)
        bg_img.place(x=0,y=200,width=1530,height=710)

        title_lbl = Label( bg_img, text="ATTENDANCE MANAGEMENT SYSTEM", font=("times new roman",35, "bold"),bg="white", fg="slateblue")
        title_lbl.place(x=0,y=0, width=1530,height=45)

        main_frame=Frame(bg_img,bd=2,bg="white")
        main_frame.place(x=20,y=55,width=1480,height=600)

        # Left Frame
        Left_frame=LabelFrame(main_frame,bd=2,bg="white",relief=RIDGE,text="Student Attendance Details",font=("times new roman",12,"bold"))
        Left_frame.place(x=10,y=10,width=730,height=580)

        img_left = Image.open(r"D:\Face Recognition System\images\img2.jpeg")
        img_left = img_left.resize((720,130),Image.Resampling.LANCZOS)
        self.photoimg_left=ImageTk.PhotoImage(img_left)

        f_lbl= Label(Left_frame,image=self.photoimg_left)
        f_lbl.place(x=5,y=0,width=720,height=130)

        left_inside_frame=Frame(Left_frame,bd=2,relief=RIDGE,bg="white")
        left_inside_frame.place(x=0,y=135,width=720,height=370)

        # Labels and Entries
        Label(left_inside_frame,text="AttendanceID:",font=("times new roman",13,"bold"),bg="white").grid(row=0,column=0,padx=10,pady=5,sticky=W)
        ttk.Entry(left_inside_frame,width=20,textvariable=self.var_atten_id,font=("times new roman",13,"bold")).grid(row=0,column=1,padx=10,pady=5,sticky=W)

        Label(left_inside_frame,text="Roll:",bg="white",font="comiscsans 11 bold").grid(row=0,column=2,padx=4,pady=8)
        ttk.Entry(left_inside_frame,width=22,textvariable=self.var_atten_roll,font="comiscsans 11 bold").grid(row=0,column=3,pady=8)

        Label(left_inside_frame,text= "Name:",font="comiscsans 11 bold").grid(row=1,column=0)
        ttk.Entry(left_inside_frame,width=22,textvariable=self.var_atten_name,font="comiscsans 11 bold").grid(row=1,column=1,pady=8)

        Label(left_inside_frame,text="Department:",bg="white",font="comiscsans 11 bold").grid(row=1,column=2)
        ttk.Entry(left_inside_frame,width=22,textvariable=self.var_atten_dep,font="comiscsans 11 bold").grid(row=1,column=3,pady=8)

        Label(left_inside_frame,text="Time:",bg ="white",font="comiscsans 11 bold").grid(row=2,column=0)
        ttk.Entry(left_inside_frame,width=22,textvariable=self.var_atten_time,font="comiscsans 11 bold").grid(row=2,column=1,pady=8)

        Label(left_inside_frame,text="Date:",bg ="white",font="comiscsans 11 bold").grid(row=2,column=2)
        ttk.Entry(left_inside_frame,width=22,textvariable=self.var_atten_date,font="comiscsans 11 bold").grid(row=2,column=3,pady=8)

        Label(left_inside_frame,text="Attendance Status",bg="white",font="comiscsansns 11 bold").grid(row=3,column=0)
        self.atten_status=ttk.Combobox(left_inside_frame,width=20,textvariable=self.var_atten_attendance,font="comiscsansns 11 bold", state="readonly")
        self.atten_status["values"]=("Status","Present","Absent")
        self.atten_status.grid(row=3,column=1,pady=8)
        self.atten_status.current(0)

        # Button Frame
        btn_frame = Frame (left_inside_frame, bd =2 , relief = RIDGE, bg="white")
        btn_frame.place(x=0,y=300, width = 715, height=40)

        Button(btn_frame, text = "Import csv",command=self.importCsv,width= 17, font =("times new roman", 13, "bold"),bg="navyblue",fg="white").grid(row=0,column=0)
        Button(btn_frame, text = "Export csv",command=self.exportCsv, width= 17, font =("times new roman", 13, "bold"),bg="navyblue",fg="white").grid(row=0,column=1)
        Button(btn_frame, text = "Update", command=self.update_data, width= 17, font =("times new roman", 13, "bold"),bg="navyblue",fg="white").grid(row=0,column=2)
        Button(btn_frame, text = "Reset",command=self.reset_data,width= 17, font =("times new roman", 13, "bold"),bg="navyblue",fg="white").grid(row=0,column=3)

        # Right Frame
        Right_frame = LabelFrame(main_frame, bd=2, bg="white", relief=RIDGE, text=" Attendance Details", font=("times new roman", 12, "bold"))
        Right_frame.place(x=750, y=10, width=720, height=580)

        table_frame = Frame (Right_frame, bd =2 , relief = RIDGE, bg="white")
        table_frame.place(x=5,y=5, width =700, height=445)

        scroll_x=ttk.Scrollbar(table_frame,orient=HORIZONTAL)
        scroll_y=ttk.Scrollbar(table_frame,orient=VERTICAL)

        self.AttendanceReportTable=ttk.Treeview(table_frame,column=("id","roll","name","dep","time","date","attendance"),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)

        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)
        scroll_x.config(command=self.AttendanceReportTable.xview)
        scroll_y.config(command=self.AttendanceReportTable.yview)

        self.AttendanceReportTable.heading("id",text="Attendance ID")
        self.AttendanceReportTable.heading("roll",text="Roll")
        self.AttendanceReportTable.heading("name",text="Name")
        self.AttendanceReportTable.heading("dep",text="Department")
        self.AttendanceReportTable.heading("time",text="Time")
        self.AttendanceReportTable.heading("date",text="Date")
        self.AttendanceReportTable.heading("attendance",text="Attendance")
        self.AttendanceReportTable["show"]="headings"

        for col in ("id","roll","name","dep","time","date","attendance"):
            self.AttendanceReportTable.column(col,width=100)

        self.AttendanceReportTable.pack(fill=BOTH,expand=1)
        self.AttendanceReportTable.bind("<ButtonRelease>",self.get_cursor)

    def fetchData(self,rows):
        self.AttendanceReportTable.delete(*self.AttendanceReportTable.get_children())
        for i in rows:
            self.AttendanceReportTable.insert("",END,values=i)

    def importCsv(self):
        global mydata
        mydata.clear()
        fln = filedialog.askopenfilename(initialdir=os.getcwd(),title="Open CSV",filetypes=(("CSV File", "*.csv"), ("ALL File", "*.*")),parent=self.root)
        with open(fln) as myfile:
            csvread=csv.reader(myfile,delimiter=",")
            for i in csvread:
                mydata.append(i)
            self.fetchData(mydata)

    def exportCsv(self):
        try:
            if len(mydata)<1:
                messagebox.showerror("No data", "No data found to export",parent=self.root)
                return False
            fln = filedialog.asksaveasfilename(initialdir=os.getcwd(),title="Save CSV",filetypes=(("CSV File", "*.csv"), ("ALL File", "*.*")),parent=self.root)
            with open(fln,mode="w",newline="") as myfile:
                exp_write=csv.writer(myfile,delimiter=",")
                for i in mydata:
                    exp_write.writerow(i)
                messagebox.showinfo("Data Export","Your data exported to "+os.path.basename(fln)+" successfully")
        except Exception as es:
            messagebox.showerror("Error",f"Due To :{str(es)}",parent=self.root)

    def get_cursor(self,event=""):
        cursor_row= self.AttendanceReportTable.focus()
        content=self.AttendanceReportTable.item(cursor_row)
        rows=content['values']
        self.var_atten_id.set(rows[0])
        self.var_atten_roll.set(rows[1])
        self.var_atten_name.set(rows[2])
        self.var_atten_dep.set(rows[3])
        self.var_atten_time.set(rows[4])
        self.var_atten_date.set(rows[5])
        self.var_atten_attendance.set(rows[6])

    def reset_data(self):
        self.var_atten_id.set("")
        self.var_atten_roll.set("")
        self.var_atten_name.set("")
        self.var_atten_dep.set("")
        self.var_atten_time.set("")
        self.var_atten_date.set("")
        self.var_atten_attendance.set("")

    def update_data(self):
        selected = self.AttendanceReportTable.focus()
        if not selected:
            messagebox.showerror("Error", "No row selected to update", parent=self.root)
            return

        updated_values = (
            self.var_atten_id.get(),
            self.var_atten_roll.get(),
            self.var_atten_name.get(),
            self.var_atten_dep.get(),
            self.var_atten_time.get(),
            self.var_atten_date.get(),
            self.var_atten_attendance.get()
        )

        self.AttendanceReportTable.item(selected, values=updated_values)

        index = self.AttendanceReportTable.index(selected)
        if 0 <= index < len(mydata):
            mydata[index] = updated_values

        messagebox.showinfo("Success", "Record updated successfully", parent=self.root)


if __name__=="__main__":  
    root=Tk()
    obj=Attendance(root)
    root.mainloop()
