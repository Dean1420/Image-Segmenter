import tkinter as tk
from tkinter import font
from tkinter import filedialog
from PIL import Image, ImageTk
import numpy as np
from collections.abc import Callable 


def create_button(files :tk.Frame, row : int, column :int, label :str, func :Callable) -> tk.Button:
    """_summary_

    Args:
        files (tk.Frame): _description_
        row (int): _description_
        column (int): _description_
        label (str): _description_
        func (function): _description_

    Returns:
        tk.Button: _description_
    """
    PADY : float = (10, 10)
    PADX : float = (10, 10)
    BORDER_WIDTH : float = 2
    RELIEF : str = "solid"
    FONT :font.Font = font.Font(family="Arial", size=12, weight="bold")
    BG = "white"
    button: tk.Button = tk.Button(files,
                                text=label,
                                command=func,
                                borderwidth=BORDER_WIDTH,
                                relief=RELIEF,
                                font=FONT,
                                bg=BG
                                )
    button.grid(row=row, column=column , sticky="nsew", pady=PADY, padx=PADX)
    
    return button