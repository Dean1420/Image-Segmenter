import tkinter as tk
from PIL import Image
from tkinter import font

from .Layout import Layout

from .SharedData import SharedData
from .Canvas import Canvas
from .Buttons import Buttons


class Application(tk.Frame):

    def __init__(self, master=None):
        super().__init__(master)

        self.master = master
        self.grid()

        self.create_widgets()

    def create_widgets(self):
        
        self.layout :Layout = Layout(self.master)
        
        self.shared_data :SharedData = SharedData()  
        self.canvas :Canvas = Canvas(self.layout,
                                     self.shared_data
                                     )
        self.buttons :Buttons = Buttons(self.layout,
                                        self.shared_data
                                        )



def start_application():
    root : tk.Tk = tk.Tk()
    root.title("Segmenter")
    root.geometry("1480x920")

    app : Application = Application(master=root)
    app.mainloop()


