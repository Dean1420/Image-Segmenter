import tkinter as tk
from PIL import Image, ImageTk
import numpy as np

from .Layout import Layout
from .SharedData import SharedData

class Canvas():
    
    def __init__(self, layout : Layout, shared_data :SharedData):
        self.layout = layout.render
        self.shared :SharedData = shared_data
        
        BG : str = "white"
        self.canvas : tk.Canvas = tk.Canvas(layout.render,
                                            bg=BG,
                                            cursor="cross")
        
        self.canvas.grid(sticky="nsew")
        layout.render.rowconfigure(0, weight=1)
        layout.render.columnconfigure(0, weight=1)
        
        self.shared.canvas.canvas = self.canvas
        self.shared.canvas.height = self.canvas.winfo_width()
        self.shared.canvas.width = self.canvas.winfo_height()
        self.shared.canvas.redraw_bboxes = self.redraw_bboxes
        self.shared.canvas.redraw_points = self.redraw_points
                
      
        
      
        
        self.canvas.bind("<Configure>", self.on_canvas_resize)
        self.canvas.bind("<ButtonPress-1>", self.on_left_click) 
        self.canvas.bind("<B1-Motion>", self.on_hold_left_click_and_move)
        self.canvas.bind("<ButtonRelease-1>", self.on_left_click_release)
        
        
        
    def on_canvas_resize(self, event):
        self.canvas.delete("all")
        self.shared.images.draw_image()
        self.redraw_bboxes()
        self.redraw_points()
        
        
    def on_left_click(self, event):
        ratio_x, ratio_y = self.shared.images.canvas_position_to_image_ratios(event.x, event.y)
        if ratio_x is None:
                return
        canvas_x, canvas_y = self.shared.images.image_ratios_to_canvas_position_inside_image(ratio_x, ratio_y)
        
        if self.shared.flags.bbox_selecter_is_active:
            self.shared.bbox.ratio_x_0 = ratio_x
            self.shared.bbox.ratio_y_0 = ratio_y
            self.draw_bbox(canvas_x, canvas_y)
            
        if self.shared.flags.point_selecter_is_active:
            ratio_x, ratio_y = self.shared.images.canvas_position_to_image_ratios(canvas_x, canvas_y)
            self.shared.point.ratio_x = ratio_x
            self.shared.point.ratio_y = ratio_y
            self.shared.point.save()
            self.draw_cross(canvas_x, canvas_y)
    
    
    def on_hold_left_click_and_move(self, event):
        if self.shared.flags.bbox_selecter_is_active and self.shared.bbox.current_id:
            # Convert current position to ratio
            ratio_x, ratio_y = self.shared.images.canvas_position_to_image_ratios(event.x, event.y)
            
            if ratio_x is None:
                return
            
            # Convert both corners to canvas coordinates
            canvas_x, canvas_y = self.shared.images.image_ratios_to_canvas_position_inside_image(ratio_x, ratio_y)
            
            # Update rectangle
            self.canvas.coords(self.shared.bbox.current_id,
                               self.shared.bbox.x_0, self.shared.bbox.y_0,
                               canvas_x, canvas_y
                               )
                        
    
    def on_left_click_release(self, event):
        
        if self.shared.flags.bbox_selecter_is_active and self.shared.bbox.current_id:
            # Convert final position to ratio
            ratio_x, ratio_y = self.shared.images.canvas_position_to_image_ratios(event.x, event.y)
            
            if ratio_x is None:
                self.canvas.delete(self.shared.bbox.current_id)
                self.shared.bbox.current_id = None
                return
            
            # Store bbox as ratios (x0, y0, x1, y1) in range 0.0-1.0
            self.shared.bbox.ratio_x_1 = ratio_x
            self.shared.bbox.ratio_y_1 = ratio_y
            self.shared.bbox.save()
            
            
            # Reset state
            self.shared.bbox.ratio_x_0 = None
            self.shared.bbox.ratio_y_0 = None
            self.shared.bbox.ratio_x_0 = None
            self.shared.bbox.ratio_x_0 = None
            self.shared.bbox.current_id = None
    
    
    def draw_bbox(self, canvas_x, canvas_y):
        # Store start position
            self.shared.bbox.x_0 = canvas_x
            self.shared.bbox.y_0 = canvas_y
            
            # Draw initial rectangle
            self.shared.bbox.current_id = self.canvas.create_rectangle(
                canvas_x, canvas_y, canvas_x, canvas_y,
                outline="red", width=2, tags="rectangle"
                )
            
    def draw_cross(self, canvas_x, canvas_y):
        SCALE :int = 21
        WIDTH :int = 7
        self.canvas.create_line(canvas_x - 1 * SCALE,
                                canvas_y - 1 * SCALE,
                                canvas_x + 1 * SCALE,
                                canvas_y + 1 * SCALE,
                                width=WIDTH,
                                tags="line"
                                )
        self.canvas.create_line(canvas_x - 1  * SCALE,
                                canvas_y + 1  * SCALE,
                                canvas_x + 1  * SCALE,
                                canvas_y - 1  * SCALE,
                                width=WIDTH,
                                tags="line"
                                )


     
    def redraw_bboxes(self):
        for (ratio_x_0, ratio_y_0, ratio_x_1, ratio_y_1) in self.shared.bbox.ratio_list:
            # Convert ratios to current canvas coordinates
            x_0, y_0 = self.shared.images.image_ratios_to_canvas_position_inside_image(ratio_x_0, ratio_y_0)
            x_1, y_1 = self.shared.images.image_ratios_to_canvas_position_inside_image(ratio_x_1, ratio_y_1)
            
            if x_0 is not None:
                self.canvas.create_rectangle(
                    x_0, y_0, x_1, y_1,
                    outline="red", width=2,
                    tags="rectangle"
                )
            
    def redraw_points(self):
        for (ratio_x, ratio_y) in self.shared.point.ratio_list:
            if ratio_x is None or ratio_y is None:
                continue
            # Convert ratios to current canvas coordinates
            canvas_x, canvas_y = self.shared.images.image_ratios_to_canvas_position_inside_image(ratio_x, ratio_y)
        
            if canvas_x is not None:
                self.draw_cross(canvas_x, canvas_y)