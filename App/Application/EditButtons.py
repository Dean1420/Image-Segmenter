import tkinter as tk
import numpy as np
from PIL import Image


from .SharedData import SharedData
from .CreateWidgets import create_button

class EditButtons():

    def __init__(self,  edit: tk.Frame, shared_data :SharedData):
        self.edit : tk.Frame = edit
        self.shared :SharedData = shared_data
                
        self.delete_masked :tk.Button = create_button(edit,
                                                          0,
                                                          0,
                                                          "Delete Masked",
                                                          self.delete_masked_area
                                                          )
        
        self.delete_background :tk.Button = create_button(edit,
                                                          1,
                                                          0,
                                                          "Delete Background",
                                                          self.delete_background_area
                                                          )
        
        edit.rowconfigure(0, weight=1) 
        edit.rowconfigure(1, weight=1)
        
        edit.columnconfigure(0, weight=1) 
        
        
        
    def delete_masked_area(self):
        # Create a copy to modify
        result = self.shared.images.numpy_original.copy()
        
        # Set all 3 channels to white where mask exists
        result[self.shared.images.numpy_mask != 0] = [255, 255, 255]
        
        self.shared.images.numpy_to_save[self.shared.images.numpy_mask != 0] = [255, 255, 255, 0]
        
        self.shared.images.numpy_original = result
        self.shared.images.image = Image.fromarray(np.uint8(result))
        self.shared.point.ratio_list.clear()
        self.shared.bbox.ratio_list.clear()
        self.shared.redraw_everything()
        
        
        
    def delete_background_area(self):
        # Create a copy to modify
        result = self.shared.images.numpy_original.copy()
        
        # Set all 3 channels to white where mask exists
        result[self.shared.images.numpy_mask == 0] = [255, 255, 255]
        
        self.shared.images.numpy_to_save[self.shared.images.numpy_mask == 0] = [255, 255, 255, 0]

        
        self.shared.images.numpy_original = result
        self.shared.images.image = Image.fromarray(np.uint8(result))
        self.shared.point.ratio_list.clear()
        self.shared.bbox.ratio_list.clear()
        self.shared.redraw_everything()