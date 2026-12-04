import json 
import numpy as np 
import cv2 
import matplotlib.pyplot as plt 

file_path = "C:/Users/aover/Downloads/SAMAPAarea2.json" 

# Pixel and micrometer conversion 
scale_bar_px = 505.0 
scale_bar_um = 50.0 
pixel_to_um = scale_bar_um / scale_bar_px 

# opening the json file and loading the data 
with open(file_path, "r") as file: 
    data = json.load(file) 

diameters_px = [] 
diameters_um = [] 

print(f"Now processing {len(data['shapes'])} outlines from json image!") 

# measuring the diameters 
for idx, shape in enumerate(data["shapes"]):             
    points = np.array(shape["points"], dtype = np.int32) 
    if len(points) < 3: 
        continue 
        
    bounding_box = cv2.minAreaRect(points) 
    (x, y), (width, height), angle = bounding_box 
    
    fiber_width_px = min(width, height) 
    if fiber_width_px <= 3.0: 
        continue 
        
    fiber_width_um = fiber_width_px * pixel_to_um 
    
    diameters_px.append(fiber_width_px)
    diameters_um.append(fiber_width_um)
    
    shape_label = shape.get("label") 
    print(f"Shape #{shape_label}: {fiber_width_um} um ({fiber_width_px} px)") 

# stats
if len(diameters_um) > 0:
    mean_diameter = np.mean(diameters_um) 
    stdv_diameter = np.std(diameters_um) 

    print("\nThe results!") 
    print(f"Number of fibers processed: {len(diameters_um)}") 
    print(f"Mean fiber diameter: {mean_diameter} um") 
    print(f"Standard deviation of fiber diameters: {stdv_diameter} um") 

    # plotting data 
    plt.figure(figsize=(8, 5)) 
    plt.hist(diameters_um, bins=15, color='gold', edgecolor='black', alpha=0.7) 
    plt.axvline(mean_diameter, color='red', linestyle='dashed', linewidth=2, label=f'Mean: {mean_diameter:.2f} µm') 
    plt.title("Python and SAM Method: Fiber Diameter Distribution") 
    plt.xlabel("Diameter (µm)") 
    plt.ylabel("Frequency (Count)") 
    plt.legend() 
    plt.grid(axis='y', alpha=0.3) 
    plt.show()
else:
    print("\nError: No shapes passed the 3-pixel width threshold. Check your data or shapes!")
