from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from student import Student
import os
from train import Train
from face_recognition import Face_Recognition
from attendance import Attendance
from developer import Developer
from help import Help  # Make sure the filename is `help.py`




# to open student page interface



class Face_Recognition_System:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1920x1080+0+0")
        self.root.title("Face Recognition System")

        
        # Top Label
        bg_img = Frame(self.root, bg="#0F172A")  # dark navy background
        bg_img.place(x=0, y=70, width=1530, height=710)

       
        # Header Bar
        header = Frame(self.root, bg="#1E3A8A", height=70)  # navy blue
        header.place(x=0, y=0, width=1530, height=70)

        title_lbl = Label(header, text="Face Recognition System",
        font=("Helvetica", 28, "bold"), bg="#1E3A8A", fg="white")
        title_lbl.pack(pady=15)

        # Student Button
        img4 = Image.open(r"D:\Face Recognition System\images\student.jpg")
        img4 = img4.resize((220, 220), Image.Resampling.LANCZOS)
        self.photoimg4 = ImageTk.PhotoImage(img4)

        b1 = Button(bg_img, image=self.photoimg4, command=self.student_details, cursor="hand2")
        b1.place(x=200, y=100, width=220, height=220)

        b1_1 = Button(bg_img, text="Student Details", command=self.student_details,
        cursor="hand2", font=("times new roman", 15, "bold"),
        bg="darkblue", fg="white")
        b1_1.place(x=200, y=300, width=220, height=40)

        # Face Detector Button
        img5 = Image.open(r"D:\Face Recognition System\images\detectface.jpg")
        img5 = img5.resize((220, 220), Image.Resampling.LANCZOS)
        self.photoimg5 = ImageTk.PhotoImage(img5)

        b2 = Button(bg_img, image=self.photoimg5, cursor="hand2",command=self.face_data)
        b2.place(x=500, y=100, width=220, height=220)

        b2_1 = Button(bg_img, text="Face Detector",command=self.face_data, cursor="hand2",
        font=("times new roman", 15, "bold"), bg="darkblue", fg="white")
        b2_1.place(x=500, y=300, width=220, height=40)

        # Attendance Button
        img6 = Image.open(r"D:\Face Recognition System\images\attend.jpeg")
        img6 = img6.resize((220, 220), Image.Resampling.LANCZOS)
        self.photoimg6 = ImageTk.PhotoImage(img6)

        b3 = Button(bg_img, image=self.photoimg6, cursor="hand2", command=self.attendance_data)
        b3.place(x=800, y=100, width=220, height=220)

        b3_1 = Button(bg_img, text="Attendance", cursor="hand2",command=self.attendance_data,
        font=("times new roman", 15, "bold"), bg="darkblue", fg="white")
        b3_1.place(x=800, y=300, width=220, height=40)

        # Help Desk Button
        img7 = Image.open(r"D:\Face Recognition System\images\helpdesk.jpeg")
        img7 = img7.resize((220, 220), Image.Resampling.LANCZOS)
        self.photoimg7 = ImageTk.PhotoImage(img7)

        b4 = Button(bg_img, image=self.photoimg7, cursor="hand2", command=self.help_data)
        b4.place(x=1100, y=100, width=220, height=220)

        b4_1 = Button(bg_img, text="Help Desk", cursor="hand2",  command=self.help_data,
        font=("times new roman", 15, "bold"), bg="darkblue", fg="white")
        b4_1.place(x=1100, y=300, width=220, height=40)

        # Train Face Button
        img8 = Image.open(r"D:\Face Recognition System\images\trainface.jpeg")
        img8 = img8.resize((220, 220), Image.Resampling.LANCZOS)
        self.photoimg8 = ImageTk.PhotoImage(img8)

        b5 = Button(bg_img, image=self.photoimg8, cursor="hand2", command=self.train_data)
        b5.place(x=200, y=380, width=220, height=220)

        b5_1 = Button(bg_img, text="Train Data", cursor="hand2",
        font=("times new roman", 15, "bold"), bg="darkblue", fg="white")
        b5_1.place(x=200, y=580, width=220, height=40)

        # Photo Button
        img9 = Image.open(r"D:\Face Recognition System\images\takephoto.jpeg")
        img9 = img9.resize((220, 220), Image.Resampling.LANCZOS)
        self.photoimg9 = ImageTk.PhotoImage(img9)

        b6 = Button(bg_img, image=self.photoimg9, cursor="hand2",command=self.open_img)
        b6.place(x=500, y=380, width=220, height=220)

        b6_1 = Button(bg_img, text="Photo", cursor="hand2",
        font=("times new roman", 15, "bold"), bg="darkblue", fg="white")
        b6_1.place(x=500, y=580, width=220, height=40)

        # Developer Button
        img10 = Image.open(r"D:\Face Recognition System\images\developer.jpeg")
        img10 = img10.resize((220, 220), Image.Resampling.LANCZOS)
        self.photoimg10 = ImageTk.PhotoImage(img10)

        b7 = Button(bg_img, image=self.photoimg10, cursor="hand2",command=self.developer_data)
        b7.place(x=800, y=380, width=220, height=220)

        b7_1 = Button(bg_img, text="Developer", cursor="hand2",command=self.developer_data,
        font=("times new roman", 15, "bold"), bg="darkblue", fg="white")
        b7_1.place(x=800, y=580, width=220, height=40)

        # Exit Button
        img11 = Image.open(r"D:\Face Recognition System\images\exitbutton.jpeg")
        img11 = img11.resize((220, 220), Image.Resampling.LANCZOS)
        self.photoimg11 = ImageTk.PhotoImage(img11)

        b8 = Button(bg_img, image=self.photoimg11, cursor="hand2",command=self.root.destroy)
        b8.place(x=1100, y=380, width=220, height=220)

        b8_1 = Button(bg_img, text="Exit", cursor="hand2",command=self.root.destroy,
        font=("times new roman", 15, "bold"), bg="darkblue", fg="white")
        b8_1.place(x=1100, y=580, width=220, height=40)
        
        
     #function buttons:   
    def open_img(self):
        os.startfile(r="D:\Face Recognition System\data")    

    # ============ Function Button ========== #
    def student_details(self):
        self.new_window = Toplevel(self.root)
        self.app = Student(self.new_window)
        
     # ============ Function Button ========== #
    def train_data(self):
        self.new_window = Toplevel(self.root)
        self.app = Train(self.new_window)   
        
    def face_data(self):
        self.new_window = Toplevel(self.root)
        self.app = Face_Recognition(self.new_window)    
        
        
    def attendance_data(self):
        self.new_window = Toplevel(self.root)
        self.app = Attendance(self.new_window)    
    
    def help_data(self):
        self.new_window = Toplevel(self.root)
        self.app = Help(self.new_window)    
        
    def developer_data(self):
        self.new_window = Toplevel(self.root)
        self.app = Developer(self.new_window)    
    
    
 


if __name__ == "__main__":
    root = Tk()
    app = Face_Recognition_System(root)
    root.mainloop()

