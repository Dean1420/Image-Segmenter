import tkinter as tk
from PIL import Image
import numpy as np
import cv2

from .SharedData import SharedData
from .CreateWidgets import create_button
from .Image_Operations.SAM2 import Segmentation

class MaskButtons():

    def __init__(self,  mask: tk.Frame, shared_data :SharedData):
        self.mask : tk.Frame = mask
        self.shared :SharedData = shared_data
        self.segmentation :Segmentation = Segmentation()

                
        self.select_bounding_box :tk.Button = create_button(mask,
                                                          0,
                                                          0,
                                                          "Select Bounding Box",
                                                          self.bbox_selecter
                                                          )
        
        self.select_point :tk.Button = create_button(mask,
                                                          1,
                                                          0,
                                                          "Select Point",
                                                          self.point_selecter
                                                          )
        
        self.undo_bounding_box :tk.Button = create_button(mask,
                                                          0,
                                                          1,
                                                          "Undo",
                                                          self.undo_last_bounding_box
                                                          )
        self.undo_point :tk.Button = create_button(mask,
                                                          1,
                                                          1,
                                                          "Undo",
                                                          self.undo_last_point
                                                          )
        
        self.generate_mask :tk.Button = create_button(mask,
                                                          2,
                                                          0,
                                                          "Generate Mask",
                                                          self.create_mask
                                                          )
        self.reset_to_original :tk.Button = create_button(mask,
                                                          3,
                                                          0,
                                                          "Reset Mask",
                                                          self.reset_masks
                                                          )
        
        mask.rowconfigure(0, weight=1) 
        mask.rowconfigure(1, weight=1) 
        mask.rowconfigure(2, weight=1) 
        mask.rowconfigure(3, weight=1) 
        
        mask.columnconfigure(0, weight=1)
        mask.columnconfigure(1, weight=1)
        
        
    def bbox_selecter(self):
        self.shared.flags.bbox_selecter_is_active = not self.shared.flags.bbox_selecter_is_active
        
        if not self.shared.flags.bbox_selecter_is_active:
            self.select_bounding_box.config(bg="white")
            return
        
        self.select_bounding_box.config(bg="orange")
        
        
    def point_selecter(self):
        self.shared.flags.point_selecter_is_active = not self.shared.flags.point_selecter_is_active
        
        if not self.shared.flags.point_selecter_is_active:
            self.select_point.config(bg="white")
            return
        
        self.select_point.config(bg="orange")
        
    
    def undo_last_bounding_box(self):
        if self.shared.bbox.ratio_list:
            self.shared.bbox.ratio_list.pop()
            self.shared.canvas.canvas.delete("rectangle") 
            #self.shared.canvas.redraw_bboxes()
            self.create_mask()
            
                      
    def undo_last_point(self):
        if self.shared.point.ratio_list:
            self.shared.point.ratio_list.pop()
            self.shared.canvas.canvas.delete("line")
            #self.shared.canvas.redraw_points()
            self.create_mask()


    def create_mask(self):
            
        if self.shared.images.image != None:
            h, w = self.shared.images.numpy_original.shape[:2]
            
            points = [(int(w * x_r), int(h * y_r)) for x_r, y_r in self.shared.point.ratio_list]
            
            bounding_boxes = [(int(w * x_r_0), int(h * y_r_0), int(w* x_r_1), int(h * y_r_1)) for x_r_0, y_r_0, x_r_1, y_r_1 in self.shared.bbox.ratio_list]
                    
            masks, np_mask = self.segmentation.segment_and_predict(self.shared.images.numpy_original,
                                                points=points,
                                                bounding_boxes=bounding_boxes
                                                )
            
            self.shared.images.numpy_mask = np_mask
            self.shared.images.image = Image.fromarray(np.uint8(masks))
            self.shared.redraw_everything()
    
    
    
    def reset_masks(self):
        self.shared.images.numpy_mask = None
        self.shared.images.image = Image.fromarray(np.uint8(self.shared.images.numpy_original))

        self.shared.point.ratio_list.clear()
        self.shared.bbox.ratio_list.clear()
        
        self.shared.redraw_everything()