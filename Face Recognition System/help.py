from tkinter import *
from PIL import Image, ImageTk

class Help:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")
        self.root.configure(bg="#ecf0f1")

        # === Header ===
        title_lbl = Label(
            self.root,
            text="HELP DESK",
            font=("Helvetica", 28, "bold"),
            bg="#2980b9",
            fg="white",
            padx=10,
            pady=10
        )
        title_lbl.pack(side=TOP, fill=X)

        # === Main Frame ===
        main_frame = Frame(self.root, bg="#ecf0f1")
        main_frame.place(x=0, y=70, width=1530, height=720)

        # === Contact Info Card ===
        card = Frame(main_frame, bg="white", bd=1, relief=SOLID)
        card.place(x=180, y=130, width=550, height=420)

        # Card Title
        Label(
            card,
            text="📞 Contact Information",
            font=("Helvetica", 20, "bold"),
            bg="white",
            fg="#2c3e50"
        ).pack(pady=30)

        # Contact Details
        info_items = [
            ("📧", "Email:", "skybanjara123@gmail.com"),
            ("📞", "Phone:", "+977 9861487770"),
            ("📍", "Address:", "Kavre, Nepal"),
            ("📱", "Viber:", "+977 9861487770"),
        ]

        for icon, label, value in info_items:
            frame = Frame(card, bg="white")
            frame.pack(anchor="w", padx=50, pady=12)

            Label(frame, text=icon + " " + label, font=("Helvetica", 13, "bold"), bg="white", fg="#34495e").pack(side=LEFT)
            Label(frame, text=value, font=("Helvetica", 13), bg="white", fg="#2c3e50").pack(side=LEFT)

        # === Help Desk Image with Label ===
        try:
            img = Image.open(r"D:\Face Recognition System\images\deskhelp.png")
            img = img.resize((450, 450), Image.Resampling.LANCZOS)
            self.help_img = ImageTk.PhotoImage(img)

            img_frame = Frame(main_frame, bg="white", bd=1, relief=SOLID)
            img_frame.place(x=850, y=130, width=500, height=450)

            img_label = Label(img_frame, image=self.help_img, bg="white")
            img_label.pack(pady=10)

            # Removed the duplicated 'HELP DESK' label here to avoid cutting off

        except Exception as e:
            Label(main_frame, text="Image Load Error", fg="red", bg="#ecf0f1", font=("Helvetica", 12)).place(x=850, y=100)

if __name__ == "__main__":
    root = Tk()
    obj = Help(root)
    root.mainloop()
