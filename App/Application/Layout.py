import tkinter as tk

class Layout():
    
    def __init__(self, master :tk.Tk):
        self.master = master
        
        self.render = self.create_frame(master, 0, 1)
        
        self.buttons = self.create_frame(master, 0, 0)
        self.files = self.create_frame(self.buttons, 0, 0)
        self.mask = self.create_frame(self.buttons, 1, 0)
        self.edit = self.create_frame(self.buttons, 2, 0)
        
       
        master.rowconfigure(0, weight=1)   
        master.columnconfigure(0, weight=2)   
        master.columnconfigure(1, weight=32)

        self.buttons.rowconfigure(0, weight=1)
        self.buttons.rowconfigure(1, weight=1)
        self.buttons.rowconfigure(2, weight=1)
        self.buttons.columnconfigure(0, weight=1)   


    def create_frame(self, master :tk.Tk, row :int, column :int) -> tk.Frame:
        """_summary_

        Args:
            master (tk.Tk): _description_
            row (int): _description_
            column (int): _description_

        Returns:
            tk.Frame: _description_
        """
        BORDER_WIDTH : float = 1
        RELIEF : str = "solid"
        BG : str = "seashell2"

        frame :tk.Frame = tk.Frame(master,
                                    borderwidth=BORDER_WIDTH,
                                    relief=RELIEF,
                                    bg=BG
                                    )
        
        frame.grid(row=row,  column=column, sticky="nsew", padx=0, pady=0)
        return frame