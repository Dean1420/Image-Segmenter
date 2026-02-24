import numpy as np
import tkinter as tk
from PIL import Image, ImageTk

class SharedData():
    def __init__(self):

        self.bbox :_BBox = _BBox()
        self.point :_Point = _Point()
        self.flags :_Flags = _Flags()
        self.canvas :_Canvas = _Canvas()
        self.images :_Images = _Images(self.canvas)
        
    def redraw_everything(self):
        self.canvas.canvas.delete("all")
        self.images.draw_image()
        self.canvas.redraw_bboxes()
        self.canvas.redraw_points()


class _Flags():
    def __init__(self):
        self.point_selecter_is_active :bool = False
        self.bbox_selecter_is_active :bool = False


class _Canvas():
    def __init__(self):
        self.canvas :tk.Canvas = None
        self.width :int = None
        self.height :int = None
        self.redraw_points :function = None
        self.redraw_bboxes :function = None    
    
        

class _Images():
    def  __init__(self, canvas :_Canvas):
        self.canvas :_Canvas = canvas
        self.display_width :int = None
        self.display_height :int = None
        
        self.image_x :int = None
        self.image_y :int = None
        
        self.image :Image = None
        self.scaled_tk :ImageTk.PhotoImage = None 
        self.numpy_original :np.ndarray = None
        self.numpy_mask :np.ndarray = None
        self.numpy_to_save :np.ndarray = None
                
    def draw_image(self):
        if not self.image:
            return
        
        # Update canvas width
        self.canvas.width = self.canvas.canvas.winfo_width()
        self.canvas.height = self.canvas.canvas.winfo_height()
        
        # Scale image to fit canvas
        img :Image = self.image.copy()
        img.thumbnail((self.canvas.width, self.canvas.height))
        
        # Store the displayed image size
        self.display_width, self.display_height = img.size
        
        # Calculate where image is positioned (centered)
        print("Canvas width, height: ", self.canvas.width, self.canvas.height)
        self.image_x = (self.canvas.width - self.display_width) // 2
        self.image_y = (self.canvas.height - self.display_height) // 2
        
        self.scaled_tk = ImageTk.PhotoImage(img)
        self.canvas.canvas.create_image(
            self.canvas.width // 2,
            self.canvas.height // 2,
            image=self.scaled_tk,
            anchor="center"
        )
        print(self.scaled_tk)
        
    def image_ratios_to_canvas_position_inside_image(self, ratio_x, ratio_y):
        if not self.image:
            return None, None
        
        if ratio_x is None or ratio_y is None:
            return None, None
        
        image_x = self.image_x
        image_y = self.image_y
        image_w = self.display_width
        image_h = self.display_height
        
        canvas_x = image_x + ratio_x * image_w
        canvas_y = image_y + ratio_y * image_h
        
        return int(canvas_x), int(canvas_y)
        
    def canvas_position_to_image_ratios(self, canvas_x, canvas_y) -> list[float | None]:
        if not self.image:
            return None, None
        
        # Get image bounds on canvas
        image_x_0 = self.image_x
        image_y_0 = self.image_y
        
        image_w = self.display_width
        image_h = self.display_height
        image_x_1 = image_x_0 + image_w
        image_y_1 = image_y_0 + image_h
        
        
        # Check if click is within image
        if not (image_x_0 <= canvas_x <= image_x_1 
                and 
                image_y_0 <= canvas_y <= image_y_1
                ):
            return None, None
        
        # Convert to ratio relative to displayed image
        ratio_x = (canvas_x - image_x_0) / image_w
        ratio_y = (canvas_y - image_y_0) / image_h
        
        return ratio_x, ratio_y
    
    
    
class _BBox():
    def __init__(self):
        self.ratio_list = []
        
        self.x_0 :int = None
        self.y_0 :int = None
        self.x_1 :int = None
        self.y_1 :int = None
        
        self.ratio_x_0 :float = None
        self.ratio_y_0 :float = None
        self.ratio_x_1 :float = None
        self.ratio_y_1 :float = None
        
        self.current_id = None
    
    def get_image_ratios(self):
        return [self.ratio_x_0, self.ratio_y_0, self.ratio_x_1, self.ratio_y_1]
    
    def save(self):
        self.ratio_list.append(self.get_image_ratios())
        
        
class _Point():
    def __init__(self):
        self.ratio_list = []        
        self.x :int = None
        self.y :int = None
        
        self.ratio_x :float = None
        self.ratio_y :float = None
            
    def get_image_ratios(self):
        return [self.ratio_x, self.ratio_y]
    
    def save(self):
        self.ratio_list.append(self.get_image_ratios())
