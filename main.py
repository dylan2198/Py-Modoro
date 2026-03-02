import time # for counting
import threading # for having seperate threads for gui and timer
import tkinter as tk # GUI framework
from tkinter import ttk, PhotoImage # ttk includes updated widgets on top of tk


class PomodoroTimer:
    # constructor for PomodoroTimer class; this is automatically called when this class is instantiated
    def __init__(self): 
        self.root = tk.Tk() # creates root window object; self.root will now refer to the main window in the gui hierarchy
        # root.geometry, root.title, mainloop etc are methods of tkinter.Tk class
        self.root.geometry("1200x600")
        self.root.title("Pomodoro Timer")
        
        # stying of ttk widgets
        self.style = ttk.Style()
        #self.style.theme_use(themename='clam')
        #print(self.style.theme_names())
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
        
        self.pomo_timer_label = ttk.Label(self.tab1, text="45:00",font=("Ubuntu", 48))
        self.pomo_timer_label.pack(pady=20)

        self.short_break_timer_label = ttk.Label(self.tab2, text="10:00",font=("Ubuntu", 48))
        self.short_break_timer_label.pack(pady=20)

        self.long_break_timer_label = ttk.Label(self.tab3, text="15:00",font=("Ubuntu", 48))
        self.long_break_timer_label.pack(pady=20)
        
        # adding the tabs to the Notebook widget
        self.tabs.add(self.tab1, text="Pomodoro Timer")
        self.tabs.add(self.tab2, text="Short Break")
        self.tabs.add(self.tab3, text="Long Break")

        self.grid_layout = ttk.Frame(self.root)
        self.grid_layout.pack(pady=10)
        
        self.start_button = ttk.Button(self.grid_layout, text="Start", command=self.start_timer_thread) # a thread is used to seperate timers from gui behavior
        self.start_button.grid(row=0, column=0)

        self.pause_button = ttk.Button(self.grid_layout, text="Pause", command=self.pause_clock) # a thread is used to seperate timers from gui behavior
        self.pause_button.grid(row=0, column=1)

        self.reset_button = ttk.Button(self.grid_layout, text="Reset", command=self.reset_clock) # a thread is used to seperate timers from gui behavior
        self.reset_button.grid(row=0, column=2)

        self.pomo_counter_label = ttk.Label(self.grid_layout, text="Pomodoros: 0", font=("Ubuntu", 16))
        self.pomo_counter_label.grid(row=1, column=0, columnspan=3, pady=10)






        


        self.root.mainloop()


    def start_timer_thread(self):
        pass

    def start_timer(self):
        pass

    def reset_clock(self):
        pass

    def pause_clock(self):
        pass

PomodoroTimer()

