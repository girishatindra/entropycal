from tkinter import ttk, PhotoImage, messagebox, StringVar
import tkinter as tk
from lib.entropy import entropy
from lib.hibp import check_breach
import sys
import os

def resource_path(relative_path):
    base = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, relative_path)


APP_TITLE = "Entropy Calculator v1.3 | Atindra Girish"

MIN_PASSWORD_LENGTH = 8
VERY_WEAK_MAX = 35
WEAK_MAX = 50
MODERATE_MAX = 79
STRONG_MAX = 111
VERY_STRONG_MIN = 112

# Creating a object that creats the app
class App(tk.Tk):
    def __init__(self):
        super().__init__()
        try:
            self.app_icon = PhotoImage(file=resource_path("lib/entropy-icon.png"))
            self.iconphoto(False,self.app_icon)
        except Exception:
            pass
        self.title(APP_TITLE)
        self.resizable(False,False)
        self.style = ttk.Style()
        self.style.theme_use("xpnative")
        self.notebook = ttk.Notebook(self)
        self.notebook.grid(row=0,column=0,sticky="nswe")
        self.main = MainFrame(self.notebook,self.style)
        self.notebook.add(self.main,text="CHECK")
        self.main.grid_columnconfigure(0,weight=1)


# Creating a object that creates the main frame    
class MainFrame(ttk.Frame):
    def __init__(self, parent, style):
        super().__init__(parent,padding=5)
        self.parent = parent
        self.grid_columnconfigure(0,weight=1)
        style.configure("check.TButton",font=("Fixedsys 8 bold"))
        self.button_state = True
        self.logo_img = PhotoImage(file=resource_path("lib/logo.png"))
        self.close_img = PhotoImage(file=resource_path("lib/close.png"))
        self.open_img = PhotoImage(file=resource_path("lib/open.png"))
        self.logo = ttk.Label(self,image=self.logo_img,anchor="center")
        self.logo.grid(row=0,column=0,sticky="nswe",columnspan=4)
        self.label = ttk.Label(self,text="Enter Your Password",font=("Fixedsys 16 bold"),anchor="center")
        self.label.grid(row=1,column=0,sticky="we",pady=15,columnspan=4)
        self.entry = ttk.Entry(self,font=("Fixedsys 15"),show='*')
        self.entry.grid(row=2,column=0,sticky="we",pady=15)
        self.button = ttk.Button(self,image=self.close_img,padding=0,command=self.show_text)
        self.button.grid(row=2,column=2)
        self.check_btn = ttk.Button(self,text="CHECK",padding=10,command=self.check_pass,style="check.TButton")
        self.check_btn.grid(row=3,column=0,columnspan=4,pady=20)
        self.footer = ttk.Label(self,text="Made By Atindra Girish",font=("Fixedsys 8 italic"),anchor="center")
        self.footer.grid(row=10,column=0,columnspan=4,sticky="we",ipady=7)        

    def show_text(self):
        if self.button_state:
            self.entry.configure(show='')
            self.button.configure(image=self.open_img)
            self.button_state = False
        else:
            self.entry.configure(show='*')
            self.button.configure(image=self.close_img)
            self.button_state = True  
   
    def check_pass(self):
        
        if self.entry.get():
            self.check_btn.configure(state="disabled")
            try:
                entry = self.entry.get()
                info = entropy(entry)
                breach = check_breach(entry)
                hibp_error = breach.get("error",None) if breach else None
                bit = info['bit']
                data = info['data']
                try:
                    self.parent.forget(self.result)
                except AttributeError:
                    pass
                self.result = ResultFrame(self.parent,bit,data,breach,hibp_error)
                self.result.show_result_popup()
                self.parent.add(self.result,text="RESULT")
                self.parent.select(self.result)
            finally:
                self.check_btn.configure(state="normal")
                self.entry.delete(0, 'end')
        else:
            messagebox.showerror(title="Error",icon="warning", message="Please Enter The Password")
        

# Creating a object that creates the result frame                        
class ResultFrame(ttk.Frame):
    def __init__(self,parent,bit,data,breach,hibp_error):
        super().__init__(parent,borderwidth=0,padding=5)
        self.grid_columnconfigure(0,weight=1)

        self.lowercase = StringVar()
        self.uppercase = StringVar()
        self.digits = StringVar()
        self.qwerty = StringVar()
        self.length = StringVar()
        self.breach_stat = StringVar()

        self.lowercase_color = "red" if data.get('lowercase',0) == 0 else "black"
        self.uppercase_color = "red" if data.get('uppercase',0) == 0 else "black"
        self.digits_color = "red" if data.get('digit',0) == 0 else "black"
        self.qwerty_color = "red" if data.get('symbols',0) == 0 else "black"
        self.length_color = "red" if data.get('length',0) < MIN_PASSWORD_LENGTH else "black"

        if bit <= VERY_WEAK_MAX:
            self.state = "very weak"
            self.color = "#FF0D00"
        elif bit <= WEAK_MAX:
            self.state = "weak"
            self.color = "#FF9500"
        elif bit <= MODERATE_MAX:
            self.state = "moderate"
            self.color = "#FFCC00"
        elif bit <= STRONG_MAX:
            self.state = "strong"
            self.color = "#34C759"
        elif bit >= VERY_STRONG_MIN:
            self.state = "very strong"
            self.color = "#007AFF"

      
        if hibp_error:
            self.breach_label = ttk.Label(self,text="An Error Occurred - Please try again later",font=("Fixedsys 16 bold"),anchor="center",foreground="black")
        else:
            self.breach_label = ttk.Label(self,textvariable=self.breach_stat,font=("Fixedsys 16 bold"),anchor="center",foreground="#FF0D00" if breach else"#34C759")
 

        self.label = ttk.Label(self,text=f"{bit} bits",font=("Fixedsys 20 bold"),anchor="center",foreground=f"{self.color}")
        self.label.grid(row=0,column=0, columnspan=3,pady=20,sticky="we")
        self.hr = ttk.Separator(self,orient="horizontal")
        self.hr.grid(row=1,column=0,columnspan=3,ipady=20,ipadx=150) 
        self.hr2 = ttk.Separator(self,orient="horizontal")
        self.hr2.grid(row=10,column=0,columnspan=3,ipady=5,ipadx=200) 
        self.uppercase_label = ttk.Label(self,textvariable=self.uppercase,font=("Fixedsys 8"),anchor="w",foreground=self.uppercase_color)
        self.lowercase_label = ttk.Label(self,textvariable=self.lowercase,font=("Fixedsys 8"),anchor="w",foreground=self.lowercase_color)
        self.digits_label = ttk.Label(self,textvariable=self.digits,font=("Fixedsys 8"),anchor="w",foreground=self.digits_color)
        self.qwerty_label = ttk.Label(self,textvariable=self.qwerty,font=("Fixedsys 8"),anchor="w",foreground=self.qwerty_color)
        self.length_label = ttk.Label(self,textvariable=self.length,font=("Fixedsys 8"),anchor="w",foreground=self.length_color)
        self.breach_label.grid(row=11,column=0,columnspan=3,sticky="swe",pady=30)
        self.uppercase_label.grid(row=2,column=0,sticky='w',pady=10,ipadx=15,padx=10)
        self.lowercase_label.grid(row=3,column=0,sticky='w',pady=10,ipadx=15,padx=10)
        self.digits_label.grid(row=4,column=0,sticky='w',pady=10,ipadx=15,padx=10)
        self.qwerty_label.grid(row=5,column=0,sticky='w',pady=10,ipadx=15,padx=10)
        self.length_label.grid(row=6,column=0,sticky='w',pady=10,ipadx=15,padx=10)

        self.vr = ttk.Separator(self,orient="vertical")
        self.vr.grid(row=2,column=1,rowspan=7,ipady=110,ipadx=20,pady=30) 

        self.stat = StatFrame(self)
        self.stat.grid(row=2,column=2,sticky="e",rowspan=7,padx=10,pady=10,ipadx=20)

        self.lowercase.set(f"Lowercase Alphabets (a-z): {data.get('lowercase',0)}")
        
        self.uppercase.set(f"Uppercase Alphabets (A-Z): {data.get('uppercase',0)}")
        
        self.digits.set(f"Digits (0-9): {data.get('digit',0)}")
        
        self.qwerty.set(f"Qwerty Symbols (!@#$%^&*): {data.get('symbols',0)}")
        
        self.length.set(f"Length (minimum {MIN_PASSWORD_LENGTH}): {data.get('length',0)}")

        self.breach_stat.set(f"Found in {int(breach['count']):,} known breaches" if breach else "Your password is unique")

    def show_result_popup(self): 
        messagebox.showinfo(
            title="Entropy Result",
            icon="info",
            message=f"Your password is {self.state}",
            detail="According to NIST SP 800–63B, when passwords are used as single-factor authentication, a minimum of 15 characters is required. The 8-character minimum only applies when multi-factor authentication (MFA) is present."
        )    

# Creating a object that creates the stat frame   
class StatFrame(ttk.Frame):
    def __init__(self,parent):
        super().__init__(parent,borderwidth=10,padding=5,relief="ridge")
        self.grid_columnconfigure(0,weight=1)
        self.vweak_label = ttk.Label(self,text="0 - 35 bits",anchor="center",font=("Fixedsys 8"),foreground="#FF3B30")
        self.weak_label = ttk.Label(self,text="36 - 50 bits",anchor="center",font=("Fixedsys 8"),foreground="#FF9500")
        self.moderate_label = ttk.Label(self,text="51 - 79 bits",anchor="center",font=("Fixedsys 8"),foreground="#FFCC00")
        self.strong_label = ttk.Label(self,text="80 - 111 bits",anchor="center",font=("Fixedsys 8"),foreground="#34C759")
        self.vstrong_label = ttk.Label(self,text="112+ bits",anchor="center",font=("Fixedsys 8"),foreground="#007AFF")

        self.vweak_label.grid(row=0,column=0,sticky="we",ipady=7)
        self.weak_label.grid(row=1,column=0,sticky="we",ipady=7)
        self.moderate_label.grid(row=2,column=0,sticky="we",ipady=7)
        self.strong_label.grid(row=3,column=0,sticky="we",ipady=7)
        self.vstrong_label.grid(row=4,column=0,sticky="we",ipady=7)


if __name__ == "__main__":
    app = App()
    app.mainloop()