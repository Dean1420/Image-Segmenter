import tkinter as tk
from tkinter import filedialog
from PIL import Image
import numpy as np


from .SharedData import SharedData
from .CreateWidgets import create_button

class FileButtons():
    def __init__(self, files : tk.Frame, shared_data :SharedData):
        self.file : tk.Frame = files
        self.shared :SharedData = shared_data
                
        self.import_image :tk.Button = create_button(files,
                                                     0,
                                                     0,
                                                     "Import Image",
                                                     self.import_image_file
                                                     )
        self.export_image :tk.Button = create_button(files,
                                                     1,
                                                     0,
                                                     "Export Image",
                                                     self.export_image_file
                                                     )
        
        files.rowconfigure(0, weight=1) # height: import_image
        files.rowconfigure(1, weight=1) # height: export_image
        files.columnconfigure(0, weight=1) # width: import_image & export_image
    
    
        
    def import_image_file(self):
        # get path for import
        filetypes : list[tuple[str]] = [
            ("JPEG files", "*.jpg *.jpeg"),
            ("PNG files", "*.png"),
            ("All images", "*.jpg *.jpeg *.png")
            ]

        file_path : filedialog = filedialog.askopenfilename(title="Select an Image",
                                                            filetypes=filetypes
                                                            )
        
        # try importing image
        if not file_path:
            return
        
        self.shared.images.image  = Image.open(file_path).convert("RGB") # used for: render
        self.shared.images.numpy_original = np.array(self.shared.images.image) #used for: calculation
        
        rgb = np.copy(self.shared.images.numpy_original)
        self.shared.images.numpy_to_save = np.dstack([rgb, np.full(rgb.shape[:2], 255, dtype=rgb.dtype)])
        self.shared.images.draw_image()
        
        
    
    def export_image_file(self):
        # get path image export
        filetypes : list[tuple[str]] = [
            ("PNG files", "*.png")
            ]
         
        file_path = filedialog.asksaveasfilename(title="Select a destination", filetypes=filetypes, defaultextension=".png")

        # if user canceled the export
        if not file_path:
            return 

        # Convert NumPy array back to PIL Image
        image_to_save : Image = Image.fromarray(np.uint8(self.shared.images.numpy_to_save))

        # Save image
        image_to_save.save(file_path)
        print(text=f"File saved: {file_path}")
