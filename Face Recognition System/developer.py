from tkinter import *
from PIL import Image, ImageTk, ImageDraw
from tkinter import messagebox
import webbrowser

class Developer:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")
        self.root.configure(bg="#f0f0f0")
        
        self.bg_color = "#2c3e50"
        self.fg_color = "#ecf0f1"
        self.highlight_color = "#3498db"
        self.card_bg = "#ffffff"
        
        # Header
        title_frame = Frame(self.root, bg=self.bg_color)
        title_frame.place(x=0, y=0, width=1530, height=80)
        
        title_lbl = Label(title_frame, text="DEVELOPER TEAM", 
                          font=("Helvetica", 24, "bold"), 
                          bg=self.bg_color, fg=self.fg_color)
        title_lbl.pack(pady=20)
        
        # Main container
        main_content = Frame(self.root, bg="#f0f0f0")
        main_content.place(x=0, y=80, width=1530, height=710)
        
        # Horizontal alignment values
        left_x = 125
        gap = 80
        card_width = 600
        right_x = left_x + card_width + gap
        
        # Developer Info Frame
        left_frame = Frame(main_content, bg=self.card_bg, bd=2, relief=GROOVE)
        left_frame.place(x=left_x, y=50, width=card_width, height=600)
        
        # Developer Photo
        try:
            dev_img = Image.open(r"D:\Face Recognition System\images\twodeveloper.jpg")
            dev_img = dev_img.resize((200, 200), Image.Resampling.LANCZOS)
            mask = Image.new("L", (200, 200), 0)
            draw = ImageDraw.Draw(mask)
            draw.ellipse((0, 0, 200, 200), fill=255)
            dev_img.putalpha(mask)
            self.dev_photo = ImageTk.PhotoImage(dev_img)
            dev_img_label = Label(left_frame, image=self.dev_photo, bg=self.card_bg)
            dev_img_label.place(x=200, y=30)
        except Exception as e:
            messagebox.showwarning("Warning", f"Couldn't load developer photo: {str(e)}")
            Label(left_frame, text="Developer Photo", font=("Helvetica", 12), bg=self.card_bg).place(x=200, y=30, width=200, height=200)
        
        # Developer Info Text
        dev_info_frame = Frame(left_frame, bg=self.card_bg)
        dev_info_frame.place(x=50, y=250, width=500, height=300)
        
        Label(dev_info_frame, text="ABOUT OUR TEAM", font=("Helvetica", 18, "bold"), bg=self.card_bg, fg=self.bg_color).pack(pady=10)
        
        team_info = [
            ("👨‍💻", "Kundan, Prashant & Aakash", "Core Developers"),
            ("🎓", "BBIS Students", "Kathmandu University"),
            ("📧", "skybanjara123@gmail.com", "Contact Email"),
            ("🔗", "github.com/face-recognition", "Project Repository")
        ]
        
        for icon, text, subtext in team_info:
            info_frame = Frame(dev_info_frame, bg=self.card_bg)
            info_frame.pack(fill=X, pady=5)
            
            Label(info_frame, text=icon, font=("Arial", 14), bg=self.card_bg, fg=self.highlight_color, width=3).pack(side=LEFT, padx=10)
            
            text_frame = Frame(info_frame, bg=self.card_bg)
            text_frame.pack(side=LEFT)
            
            Label(text_frame, text=text, font=("Helvetica", 12, "bold"), bg=self.card_bg, fg="#333333").pack(anchor="w")
            Label(text_frame, text=subtext, font=("Helvetica", 10), bg=self.card_bg, fg="#7f8c8d").pack(anchor="w")
        
        def open_email(event):
            webbrowser.open("mailto:skybanjara123@gmail.com")
        
        for child in dev_info_frame.winfo_children():
            if isinstance(child, Frame):
                for label in child.winfo_children():
                    if isinstance(label, Label) and "skybanjara123@gmail.com" in label.cget("text"):
                        label.bind("<Button-1>", open_email)
                        label.config(fg=self.highlight_color, cursor="hand2")
        
        # University Info Frame
        right_frame = Frame(main_content, bg=self.card_bg, bd=2, relief=GROOVE)
        right_frame.place(x=right_x, y=50, width=card_width, height=600)
        
        try:
            uni_img = Image.open(r"D:\Face Recognition System\images\ku.jpg")
            uni_img = uni_img.resize((400, 200), Image.Resampling.LANCZOS)
            self.uni_photo = ImageTk.PhotoImage(uni_img)
            Label(right_frame, image=self.uni_photo, bg=self.card_bg).place(x=100, y=30)
        except Exception as e:
            messagebox.showwarning("Warning", f"Couldn't load university image: {str(e)}")
            Label(right_frame, text="University Logo", font=("Helvetica", 12), bg=self.card_bg).place(x=100, y=30, width=400, height=200)
        
        # University Info Text
        uni_info_frame = Frame(right_frame, bg=self.card_bg)
        uni_info_frame.place(x=50, y=250, width=500, height=300)
        
        Label(uni_info_frame, text="OUR UNIVERSITY", font=("Helvetica", 18, "bold"), bg=self.card_bg, fg=self.bg_color).pack(pady=10)
        
        uni_info = [
            ("🏛️", "Kathmandu University", "Dhulikhel, Kavre"),
            ("📚", "Bachelor in Business Information Systems", "School of Management"),
            ("🌐", "ku.edu.np", "Official Website"),
            ("📞", "+977-11-415100", "Contact Number")
        ]
        
        for icon, text, subtext in uni_info:
            info_frame = Frame(uni_info_frame, bg=self.card_bg)
            info_frame.pack(fill=X, pady=5)
            
            Label(info_frame, text=icon, font=("Arial", 14), bg=self.card_bg, fg=self.highlight_color, width=3).pack(side=LEFT, padx=10)
            
            text_frame = Frame(info_frame, bg=self.card_bg)
            text_frame.pack(side=LEFT)
            
            Label(text_frame, text=text, font=("Helvetica", 12, "bold"), bg=self.card_bg, fg="#333333").pack(anchor="w")
            Label(text_frame, text=subtext, font=("Helvetica", 10), bg=self.card_bg, fg="#7f8c8d").pack(anchor="w")
        
        def open_website(event):
            webbrowser.open("https://www.ku.edu.np")
        
        for child in uni_info_frame.winfo_children():
            if isinstance(child, Frame):
                for label in child.winfo_children():
                    if isinstance(label, Label) and "ku.edu.np" in label.cget("text"):
                        label.bind("<Button-1>", open_website)
                        label.config(fg=self.highlight_color, cursor="hand2")
        
        # Footer
        footer_frame = Frame(main_content, bg=self.bg_color)
        footer_frame.place(x=0, y=650, width=1530, height=60)
        
        Label(footer_frame, text="© 2023 Face Recognition System | All Rights Reserved", 
              font=("Helvetica", 10), bg=self.bg_color, fg=self.fg_color).pack(pady=20)

if __name__ == "__main__":
    root = Tk()
    obj = Developer(root)
    root.mainloop()
