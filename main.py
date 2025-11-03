import numpy 
import PIL
import PIL.Image
import PIL.ImageDraw
import Edge_detector
import Hough_Line
import Hough_Circle

#ToDo for today:
#Document the code
#Write a read me
#Test images



def point_slope_extension(x1, y1, x2, y2):
    """
    Extends a line segment using point-slope form to image boundary.
    
    Parameters:
    - x1 (int): X coordinate of first point
    - y1 (int): Y coordinate of first point
    - x2 (int): X coordinate of second point
    - y2 (int): Y coordinate of second point

    Returns:
    - tuple: (x2, y2, slope) Extended endpoint and slope of line
    """
    xer = x2-x1
    if xer == 0:
        slope = 0
    else:
        slope = (y2-y1) / (x2-x1)
    x2 = x1 + ((10000-y1) /slope) 
    
    return (x2, 10000, slope)

def get_line_endpoints(line):
    """
    Extracts and extends line endpoints from Hough transform result.
    
    Parameters:
    - line (tuple): Line parameters [theta, r, votes, endpoints]
                    where endpoints are [votes, x1, y1, x2, y2]

    Returns:
    - list: [(x1,y1), (x2,y2), slope] Extended endpoints and slope
    """
    x1 = line[3][1]
    y1 = line[3][2]
    x2 = line[3][3]
    y2 = line[3][4]
    (x2, y2, slope) = point_slope_extension(x1, y1, x2, y2)
    return [(x1, y1), (x2, y2), slope]

#Imput image (make sure it is smaller than around 200x200 if you want it faster than a half hour)
image = PIL.Image.open("squished_small.png")
#First value is the standard deviation, should be raised if the image has a lot of noise
#Second value is the threshold should be adjusted for image size
im, edge_magger = Edge_detector.color_edge_getter(image, .4, 25)
#Make an array of all the edges
X = []
arr = numpy.asarray(im)
for y in range(arr.shape[0]):
    for x in range(arr.shape[1]):
        if arr[y][x] > 0:
            X.append((x, y))

#Last two values make sure lines are reletively straight
#Value before edge_magger can be adjusted if there is still lots of noise, 
   #but the later check for the best line means that it is not as important
L = Hough_Line.hough_transform_lines(X, im.size[0], im.size[1], 180, 100, 500, edge_magger, .34, 2.8)
im2 = PIL.Image.new("1", im.size)

#Finds the two lines going in each direction with the most votes
over1 = 0
over2 = 0
lins = [None, None]
for line in L:
    endpoints = get_line_endpoints(line) 
    for (x1, y1), (x2, y2), slope in [endpoints]:
        if slope > 0 and line[3][0] > over1:
            over1 = line[3][0]
            lins[0] = [x1, y1, x2, y2]
        elif slope < 0 and line[3][0] > over2:
            over2 = line[3][0]
            lins[1] = [x1, y1, x2, y2]

#Draws the two lines
for line in lins:
    PIL.ImageDraw.Draw(im2).line((line[0], line[1], line[2], line[3]), fill=255, width=1)

#Finds the circle and draws it
#Second value is the minumum radius, should be adjusted for image size
#Third value is step size, the smaller the size, the more accurate, but slower, the result 
Circle = Hough_Circle.hough_circle(im, 35, 3)
PIL.ImageDraw.Draw(im2).ellipse((Circle[0], Circle[1], Circle[2], Circle[3]), outline = 1)
im2.save("squished_small_converted.png")