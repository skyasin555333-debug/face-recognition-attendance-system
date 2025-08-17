from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
import cv2
import os
from datetime import datetime


class Face_Recognition:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")
        
        # Configure styles
        self.style = ttk.Style()
        self.style.configure('TButton', 
                          font=("times new roman", 18, "bold"),
                          foreground="white",
                          background="dark green",
                          padding=10)

        # To store recognized IDs during the current session
        self.marked_ids = set()

        # Main title
        title_lbl = Label(self.root, text="FACE RECOGNITION", 
                         font=("times new roman", 35, "bold"),
                         bg="white", fg="green")
        title_lbl.place(x=0, y=0, width=1530, height=45)

        # Background frame
        main_frame = Frame(self.root, bg="white")
        main_frame.place(x=0, y=45, width=1530, height=745)

        # Left image
        img_left = Image.open(r"D:\Face Recognition System\images\img2.jpeg")
        img_left = img_left.resize((650, 700), Image.Resampling.LANCZOS)
        self.photoimg_left = ImageTk.PhotoImage(img_left)

        left_lbl = Label(main_frame, image=self.photoimg_left)
        left_lbl.place(x=0, y=0, width=650, height=700)

        # Right image
        img_right = Image.open(r"D:\Face Recognition System\images\img2.jpeg")
        img_right = img_right.resize((880, 700), Image.Resampling.LANCZOS)
        self.photoimg_right = ImageTk.PhotoImage(img_right)

        right_lbl = Label(main_frame, image=self.photoimg_right)
        right_lbl.place(x=650, y=0, width=880, height=700)

        # Centered button in the middle of the window
        btn_frame = Frame(main_frame, bg="white")
        btn_frame.place(relx=0.5, rely=0.9, anchor=CENTER)

        b1_1 = ttk.Button(btn_frame, text="Face Recognition", 
                         command=self.face_recog, 
                         cursor="hand2",
                         style='TButton')
        b1_1.pack(pady=20, ipadx=20, ipady=10)

        # Status bar at bottom
        self.status_var = StringVar()
        self.status_var.set("Ready")
        status_bar = Label(self.root, textvariable=self.status_var, 
                         font=("times new roman", 12),
                         bd=1, relief=SUNKEN, anchor=W)
        status_bar.place(x=0, y=770, width=1530, height=20)

    # ============================== Attendance ========================== #
    def mark_attendance(self, i, r, n, d):
        # Prevent duplicate entries per session
        if i in self.marked_ids:
            self.status_var.set(f"Already marked attendance for ID: {i}")
            return
        self.marked_ids.add(i)

        filename = "Bamma.csv"
        now = datetime.now()
        date_str = now.strftime("%d/%m/%Y")
        time_str = now.strftime("%H:%M:%S")

        # Create file if it does not exist
        if not os.path.exists(filename):
            with open(filename, "w", newline="") as f:
                f.write("ID,Roll,Name,Department,Time,Date,Attendance\n")

        # Write new attendance
        with open(filename, "a", newline="") as f:
            f.write(f"{i},{r},{n},{d},{time_str},{date_str},Present\n")
        
        self.status_var.set(f"Attendance marked for {n} (ID: {i})")

    def face_recog(self):
        def draw_boundary(img, classifier, scaleFactor, minNeighbors, color, text, clf):
            gray_image = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            features = classifier.detectMultiScale(gray_image, scaleFactor, minNeighbors)
            coord = []

            for (x, y, w, h) in features:
                id, predict = clf.predict(gray_image[y:y + h, x:x + w])
                confidence = int((100 * (1 - predict / 300)))

                conn = mysql.connector.connect(
                    host="localhost", username="root", password="System1$", database="face_recognizer"
                )
                my_cursor = conn.cursor()

                my_cursor.execute("SELECT Student_id FROM student WHERE Student_id=%s", (id,))
                result = my_cursor.fetchone()
                i = result[0] if result else "Unknown"

                my_cursor.execute("SELECT Roll FROM student WHERE Student_id=%s", (id,))
                result = my_cursor.fetchone()
                r = result[0] if result else "Unknown"

                my_cursor.execute("SELECT Name FROM student WHERE Student_id=%s", (id,))
                result = my_cursor.fetchone()
                n = result[0] if result else "Unknown"

                my_cursor.execute("SELECT Dep FROM student WHERE Student_id=%s", (id,))
                result = my_cursor.fetchone()
                d = result[0] if result else "Unknown"

                conn.close()

                if confidence > 77 and str(i) != "Unknown":
                    cv2.rectangle(img, (x, y), (x + w, y + h), color, 3)
                    cv2.putText(img, f"Id: {i}", (x, y - 75), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 3)
                    cv2.putText(img, f"Roll: {r}", (x, y - 55), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 3)
                    cv2.putText(img, f"Name: {n}", (x, y - 30), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 3)
                    cv2.putText(img, f"Dep: {d}", (x, y - 5), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 3)

                    self.mark_attendance(i, r, n, d)
                else:
                    cv2.rectangle(img, (x, y), (x + w, y + h), (0, 0, 255), 3)
                    cv2.putText(img, "Unknown Face", (x, y - 5), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 3)

                coord = [x, y, w, h]

            return coord

        def recognize(img, clf, faceCascade):
            coord = draw_boundary(img, faceCascade, 1.1, 10, (255, 25, 255), "Face", clf)
            return img

        faceCascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
        clf = cv2.face.LBPHFaceRecognizer_create()
        clf.read("classifier.xml")

        self.marked_ids.clear()  # Clear marked IDs at the start of recognition session
        self.status_var.set("Starting face recognition... Press Enter to stop")

        video_cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

        while True:
            ret, img = video_cap.read()
            img = recognize(img, clf, faceCascade)
            cv2.imshow("Welcome to Face Recognition", img)

            if cv2.waitKey(1) == 13:  # Press 'Enter' to stop
                break

        video_cap.release()
        cv2.destroyAllWindows()
        self.status_var.set("Face recognition stopped. Ready")


if __name__ == "__main__":
    root = Tk()
    obj = Face_Recognition(root)
    root.mainloop()