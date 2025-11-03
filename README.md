# Tennis Court Line and Ball Detection

This project implements computer vision algorithms to detect tennis court lines and balls in images using Hough transforms and edge detection.

## Overview

The system performs:
1. Edge detection using color Canny algorithm
2. Court line detection via Hough Line Transform
3. Tennis ball detection via Hough Circle Transform


## Usage

```python
import PIL.Image
from Edge_detector import color_edge_getter
from Hough_Line import hough_transform_lines
from Hough_Circle import hough_circle

# Load image (recommended size: 200x200 pixels)
image = PIL.Image.open("your_tennis_image.png")

# Detect edges
edges, edge_magnitudes = color_edge_getter(image, stdv=0.4, t_lo=25)

# Detect court lines
lines = hough_transform_lines(edge_points, 
                            width, height,
                            angle_divisions=180,
                            distance_divisions=100,
                            min_votes=500,
                            edge_magnitudes,
                            min_angle=0.34,
                            max_angle=2.8)

# Detect tennis ball
ball = hough_circle(edges, min_radius=35, radius_step=3)
```

## Parameters

### Edge Detection
- `stdv`: Gaussian blur standard deviation (default: 0.4)
- `t_lo`: Edge detection threshold (default: 25)

### Line Detection
- `angle_divisions`: Number of angle bins (default: 180)
- `distance_divisions`: Number of distance bins (default: 100)
- `min_votes`: Minimum votes for line detection (default: 500)
- `min_angle`: Minimum line angle in radians (default: 0.34)
- `max_angle`: Maximum line angle in radians (default: 2.8)

### Circle Detection
- `min_radius`: Minimum circle radius to detect (default: 35)
- `radius_step`: Radius increment step (default: 3)

## File Structure

- `main.py`: Main processing pipeline
- `Edge_detector.py`: Color edge detection implementation
- `Hough_Line.py`: Line detection using Hough transform
- `Hough_Circle.py`: Circle detection using Hough transform

## Algorithm Details

1. **Edge Detection**
   - Uses color tensor approach
   - Implements non-maximum suppression
   - Applies hysteresis thresholding

2. **Line Detection**
   - Hough transform accumulator array
   - Local maxima detection
   - Endpoint determination

3. **Circle Detection**
   - Circular Hough transform
   - Accumulator array voting
   - Center and radius detection

## Performance Notes

- Processing time increases with image size
- Larger radius steps improve performance but reduce accuracy
- Adjust thresholds based on image characteristics

## Limitations

- The current parameters work on still images with a camera placed on the end of a line
- Works best on clear, well-lit images
- Processing time increases significantly with image size
- May require parameter tuning for different court conditions

## Examples
 
- Three examples are provided with the '_converted' tag 
- These examples all required different paramater tuning, but still similar values
- Images to be tested should all have a similar angle
- Some minor adjusting will allow the functions to be used generally 

## Authorship

- Coded by James Durcan and Liam Turner
- Artificial intelligence was used to write docstrings and assist in writing the README