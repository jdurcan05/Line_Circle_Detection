import math
import numpy 

def is_local_max(A, m, n, i, j): 
    """
    Checks if a point is a local maximum in the accumulator array
    by comparing with its 8-connected neighbors.
    
    Parameters:
    - A (numpy.ndarray): 3D accumulator array storing line votes
    - m (int): Number of angle divisions
    - n (int): Number of distance divisions
    - i (int): Current angle index
    - j (int): Current distance index

    Returns:
    - bool: True if point is local maximum, False otherwise
    """

    for k in range(-1, 2):
        for l in range(-1, 2):
            if k == 0 and l == 0:
                continue

            i_real = i+k
            j_real = j+l

            if 0 <= i_real < m and 0 <= j_real < n:
                if A[i_real][j_real][0] > A[i][j][0]:
                    return False
                
    return True

def Ai_checker(Ai, x, y):
    """
    Updates the endpoints of a line based on new point coordinates.
    Maintains minimum and maximum y-coordinates for line endpoints.
    
    Parameters:
    - Ai (list): Current line parameters [votes, x1, y1, x2, y2]
    - x (float): X coordinate of new point
    - y (float): Y coordinate of new point

    Returns:
    - list: Updated line parameters with new endpoints
    """

    if Ai[2] > y: 
        Ai[1] = x
        Ai[2] = y
    if Ai[4] < y: 
        Ai[3] = x
        Ai[4] = y
    return Ai

def hough_transform_lines(X, M, N, m, n, smin, edge_magger, rad_min, rad_max):
    """
    Performs Hough Transform to detect lines in an edge image.
    Uses accumulator array voting and local maxima detection.
    
    Parameters:
    - X (list): List of edge point coordinates [(x,y),...]
    - M (int): Image width
    - N (int): Image height
    - m (int): Number of angle divisions
    - n (int): Number of distance divisions
    - smin (int): Minimum votes required for line detection
    - edge_magger (numpy.ndarray): Edge magnitude array
    - rad_min (float): Minimum angle in radians
    - rad_max (float): Maximum angle in radians

    Returns:
    - list: Detected lines as [(theta, r, center, endpoints),...]
    """

    xr = (.5*M, .5*N)
    d_theta = math.pi/m
    dr = numpy.sqrt(M**2+N**2)/n 
    j0 = n//2
    over_dr = 1/dr
    A = numpy.zeros((m, n, 5))
    therta = numpy.zeros((m, 3))

    for i in range(m):
        theta = d_theta*i
        therta[i] = [math.cos(theta), math.sin(theta), theta]

    for k in range(len(X)):
        (x,y) = (X[k][0]-xr[0], X[k][1]-xr[1])
        for i in range(m):
            if therta[i][2] < rad_min or therta[i][2] > rad_max:
                r = x*therta[i][0] + y*therta[i][1] 
                j = j0 + round(r*over_dr)

                #This finds the endpoints of each line
                if A[i][int(j)][0] == 0:
                    A[i][int(j)][1] = X[k][0]
                    A[i][int(j)][2] = X[k][1] 
                    A[i][int(j)][3] = X[k][0]
                    A[i][int(j)][4] = X[k][1]
                else: 
                    A[i][int(j)] = Ai_checker(A[i][int(j)], X[k][0], X[k][1])

                A[i][int(j)][0]+=edge_magger[X[k][0]][X[k][1]]
                
    L = []
    for i in range(len(A)):
        for j in range(len(A[i])):
            #Checks to see if value is above threshold and if it is a local max
            if A[i][j][0] >= smin and is_local_max(A, m, n, i, j): 
                theta = therta[i][2]
                r = (j-j0)*dr
                line = (theta, r, xr, A[i][j])
                L.append(line)

    return L
