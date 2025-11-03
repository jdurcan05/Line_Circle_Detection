import math
import numpy 
import PIL

def hough_circle(image, rad_min, rad_stepper):
    """
    Performs Hough Circle Transform to detect circles in an image.
    Uses accumulator array to find circle centers and radii.
    
    Parameters:
    - image (PIL.Image.Image): The input image to detect circles in
    - rad_min (int): Minimum radius to consider for circle detection
    - rad_stepper (int): Step size for radius increments in detection

    Returns:
    - list: [x1, y1, x2, y2] coordinates representing circle bounding box
            where (x1,y1) is top-left and (x2,y2) is bottom-right
    """
    
    CIRCLE_STEPS = 360 

    M = image.size[0]
    N = image.size[1]

    if not isinstance(image, PIL.Image.Image):
        raise TypeError("Image must be a PIL Image")

    im = numpy.asarray(image)
    rad_max = max(M, N) // 2
    accum = numpy.zeros((M,N,rad_max))
    therta = numpy.zeros((360,2))

    #Establish the angles of the circle
    for i in range(CIRCLE_STEPS):
        therta[i][1] = math.sin(math.radians(i))
        therta[i][0] = math.cos(math.radians(i))

    for u in range(M):
        for v in range(N):
            for r in range(rad_min, rad_max, rad_stepper): 
                for i in range(0, CIRCLE_STEPS):
                    #Find where the pixel is based on angle and radius
                    coser = int(u - r * therta[i][0])
                    siner = int(v - r * therta[i][1])
                    if 0 <= coser and coser < N and 0 <= siner and siner < M:
                        try:
                            if im[coser][siner] > 0:
                                accum[u][v][r] += 1
                        except:
                            exit("Error in accumulator")
    
    #Find max centerpoint and radius
    acc_max = 0
    circle = []
    for a in range(len(accum)):
        for b in range(len(accum[0])):
            for r in range(len(accum[0][0])):
                if accum[a][b][r] > acc_max:
                    acc_max = accum[a][b][r]
                    circle = [b, a, r] 
    
    #Convert to coordinates that can actually draw the circle
    tangle = []
    tangle.append(circle[0]-circle[2])
    tangle.append(circle[1]-circle[2])
    tangle.append(circle[0]+circle[2])
    tangle.append(circle[1]+circle[2])
    return tangle




