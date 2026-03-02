import time # for counting
import threading # for having seperate threads for gui and timer
import tkinter as tk # updated widgets from tkinter?
from tkinter import ttk, PhotoImage


class PomodoroTimer:
    # constructor for PomodoroTimer class; this is automatically called when this class is instantiated
    def __init__(self): 
        self.root = tk.Tk() # creates root window object; self.root will now refer to the main window in the gui hierarchy
        # root.geometry, root.title, mainloop etc are methods of tkinter.Tk() class
        self.root.geometry("600x300")
        self.root.title("Pomodoro Timer")
        
        # stying of ttk widgets
        self.style = ttk.Style()
        self.style.configure("TNotebook.Tab", font=("Ubuntu", 16))
        self.style.configure("TButton", font=("Ubuntu", 16))
        
        # creates ttk widget that allows managing of multipling windows using tabs
        self.tabs = ttk.Notebook(self.root)
        self.tabs.pack(fill="both", pady=10, expand=True)
        
        # ttk.Frame() creates a container widget where other widgets like buttons, labels, etc live
        # each frame has its own geometry manager such as pack() or grid()
        # each tab below will represent a different window such as pomo, short break, long break
        self.tab1 = ttk.Frame(self.tabs, width=600, height=100)
        self.tab2 = ttk.Frame(self.tabs, width=600, height=100)
        self.tab3 = ttk.Frame(self.tabs, width=600, height=100)
        
        # adding the tabs to the Notebook widget
        self.tabs.add(self.tab1, text="Pomodoro Timer")
        self.tabs.add(self.tab2, text="Short Break")
        self.tabs.add(self.tab3, text="Long Break")


        


        self.root.mainloop()


    def start_timer_thread(self):
        pass

    def start_timer(self):
        pass

    def reset_clock(self):
        pass

    def skip_clock(self):
        pass

PomodoroTimer()

