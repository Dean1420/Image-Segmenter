import cv2
from ultralytics import SAM
from ultralytics.engine.results import Results
import numpy as np

class Segmentation:
    def __init__(self):
        self.model : SAM = SAM("sam2.1_t.pt") # the model for segmentation
    


    def segment(self, image, points, bounding_boxes):
        """_summary_

        Args:
            image (numpy.ndarray): Matrix representation of an image
            
            points (list[tuple[int,int]]): Points with shape (x_0, y_0) which indicate which regions to segment

            bounding_boxes (list[tuple[int, int, int, int]]): Bounding boxes with shape (x_0, y_0, x_1, y_1) which restrict the segmented region

        Returns:
            list[numpy.ndarray]: List of prediction results of the model for the segmented shapes
        """
        point_count : int = len(points)
        bounding_boxes_count : int = len(bounding_boxes)
        label_count : int = point_count #+ bounding_boxes_count

        labels : list[int] = [1 for i in range(label_count)] # 1 -> point is inside shape to be segmented; 0 -> point is inside shape not to be segmented;

        # if point_count > 0 and bounding_boxes_count > 0:
        #     results = self.model(image,
        #                          bboxes=bounding_boxes,
        #                          points=points,
        #                          labels=labels
        #                          )

        # elif point_count > 0 and bounding_boxes_count == 0:
        #     results = self.model(image,
        #                          points=points,
        #                          labels=labels
        #                          )

        # elif point_count == 0 and bounding_boxes_count > 0:
        #     results = self.model(image,
        #                          bboxes=bounding_boxes,
        #                          labels=labels
        #                          )

        # else:
        #     results : Results = self.model(image)
        
        # print ("Finished Mask Predictions")
        # return results
        
        all_results = []

        # Process bounding boxes if present
        if bounding_boxes_count > 0:
            bbox_results = self.model(image, bboxes=bounding_boxes)
            all_results.extend(bbox_results)
        
        # Process points if present
        if point_count > 0:
            labels : list[int] = [1 for i in range(point_count)]
            point_results = self.model(image, points=points, labels=labels)
            all_results.extend(point_results)
        
        # If neither points nor bboxes, run without prompts
        # if point_count == 0 and bounding_boxes_count == 0:
        #     all_results = self.model(image)
        
        print("Finished Mask Predictions")
        return all_results



    def convert_segmentations_to_ndarray(self, results, height, width) -> list[np.ndarray]:
        """_summary_

        Args:
            results (ultralytics.engine.results): Results from the segmentations done by an Sam2 model

            height (int): height of segmented image
            width (int): width of segmented image


        Returns:
            list[numpy.ndarray]: Masks of the segmented shapes in black-white image matrix notation
        """
        masks = []
        for i in range(len(results)):
            if not results[i].masks or len(results[i].masks.data) == 0:
                print("No objects detected in this frame")
                continue
            
            for mask_data in results[i].masks.data:  # ALL masks
                maskTensor : np.ndarray = mask_data
                #maskTensor : np.ndarray = results[i].masks.data[0] # raw mask data 
            
                mask : np.ndarray = maskTensor.cpu().numpy().astype(np.uint8) # boolean to binary
                
                mask *= 255 # binary image to grayscale black-white
                
                mask = cv2.resize(mask, (width, height)) # resize 

                masks.append(mask)

        return masks


    def merge_masks(self, masks: list[np.ndarray]) -> np.ndarray:
        """_summary_

        Args:
            masks (numpy.ndarray): Segmented masks in image grayscale black-white matrix notation
        
        Returns:
            numpy.ndarray: Merged masks in grayscale black-white matrix notation
        """
        height, width = masks[0].shape[:2]
        merged_mask : np.ndarray = np.zeros((height,width))
        
        mask : np.ndarray
        for mask in masks:
            merged_mask = np.where((merged_mask > 0) | (mask > 0), 255, 0).astype(np.uint8)

        return merged_mask
    


    def create_overlay(self, image : np.ndarray) -> np.ndarray:
        """_summary_

        Args:
            image (np.ndarray): grayscale black-white image matrix mask

        Returns:
            np.ndarray: couloured image matrix mask
        """
        color : tuple[int, int, int] = (0, 0, 255)  # BGR: red
        height, width = image.shape[:2]
        colored_mask: np.ndarray = np.zeros((height, width, 3), dtype=np.uint8)
        
        # Apply color where mask is white (255)
        colored_mask[image > 0] = color
        
        return colored_mask



    def blend_image_with_mask(self, image : np.ndarray, mask : np.ndarray)-> np.ndarray:
        """_summary_

        Args:
            image (np.ndarray): _description_
            mask (np.ndarray): _description_

        Returns:
            np.ndarray: image blended with the mask to create an overlay effect
        """
        TRANSPARENCY : float = 0.5

        blended_frame : np.ndarray = cv2.addWeighted(image,
                                                    1 - TRANSPARENCY,
                                                    mask,
                                                    TRANSPARENCY,
                                                    0
                                                    ) # Overlays the whole frame with the colored Mask 
        masked_image = np.where((mask != 0),  blended_frame, image) # Returns the original frame everywhere, where no mask is

        return masked_image
    


    def segment_and_predict(self,  image :np.ndarray, points :list[tuple[int, int]], bounding_boxes :list[tuple[int, int, int, int]]) -> np.ndarray:
        """_summary_

        Args:
            image (np.ndarray): _description_
            points (list[tuple[int, int]]): _description_
            bounding_boxes (list[tuple[int, int, int, int]]): _description_

        Returns:
            np.ndarray: Masked image in matrix notation
        """
        results :Results = self.segment(image, points, bounding_boxes)

        height, width = image.shape[:2]
        masks :list[np.ndarray] = self.convert_segmentations_to_ndarray(results, height, width)

        # Check if masks list is empty
        if not masks or len(masks) == 0:
            # Return original image and empty mask if no segmentations
            empty_mask = np.zeros((height, width), dtype=np.uint8)
            return image, empty_mask
        
        merged_masks :np.ndarray = self.merge_masks(masks)

        mask_overlay : np.ndarray = self.create_overlay(merged_masks)
        
        
        mask_image :np.ndarray = self.blend_image_with_mask(image, mask_overlay)

        return mask_image, merged_masks