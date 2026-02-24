import tkinter as tk

from .Layout import Layout

from .SharedData import SharedData
from .FileButtons import FileButtons
from .MaskButtons import MaskButtons
from .EditButtons import EditButtons

class Buttons():
    def __init__(self, layout :Layout, shared_data :SharedData):
        self.layout :Layout = layout
        self.shared_data :SharedData = shared_data
        
        self.file :FileButtons = FileButtons(layout.files,
                                             shared_data)
         
        self.mask :MaskButtons = MaskButtons(layout.mask,
                                             shared_data
                                             )
        
        self.edit :EditButtons = EditButtons (layout.edit,
                                              shared_data
                                              )
        
