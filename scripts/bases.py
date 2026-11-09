import numpy as np
import math

#---------File for defining spell bases----------#
# every base must haave an input of n and return (x,y)

def polygon(n,radius = 1,start_angle = None):
    #Creates x,y data for an n-sided polygon
    if start_angle == None:
        start_angle = np.pi/n
    small_angle = [start_angle + i * 2*np.pi/n for i in np.arange(1,n+1)]
    x,y = (radius * np.sin(small_angle), radius * np.cos(small_angle))
    return(x,y)

def line(n):
    #makes a horizontal line of n-points
    x = np.arange(0,n)
    y = np.zeros((1,n))
    return(x,y[0])

def quadratic(n,a = 1,b=0,c=0):
    #Creates x,y data for a quadratic equation beginning at 0 and bouncing between positive and negative values
    x= [0]
    while len(x) < n:
        if -x[-1] in x:
            x.append(-x[-1] +1)
        else:
            x.append(-x[-1])
    x = np.array(x)
    y = a*x**2 +b*x+c
    return(x,y)

def circle(n,radius = 1,theta0 = 0,theta1 = -np.pi/2):
    #creates a circular base between theta0 and theta1
    #quarter_circle is 0 -> -np.pi/2
    #semi_circle is 0 -> -np.pi
    theta = np.linspace(theta0,theta1,n)
    x = radius*np.cos(theta)
    y = radius*np.sin(theta)
    return(x,y)

def cubic(n,a = 0.1,b=0,c = -0.75,d=0):
    #Creates a base accourding to the cubic function
    x = np.arange(-math.floor(n/2),math.ceil(n/2))
    y = a*x**3+b**2+c*x+d
    return(x,y)

def golden(n,lim = 3*np.pi,r = 1):
    #Creates a base accourding to the golden ratio spiral
    t = np.linspace(0,lim,n)
    g  = (1 + 5 ** 0.5) / 2 #golden ratio
    f = g**(t*g/(2*np.pi)) #factor
    x = r*np.cos(t)*f
    y = r*np.sin(t)*f
    return(x,y)

def einstein(n):
    if n != 13:
        raise NotImplementedError(f"Einstein Tile has 13 points so n must be 13. You have n={n}")
    
    points = np.array([[1.9,0],
              [3.8,0.9],
              [3.3,2.1],
              [0.8,2.4],
              [0.1,1.4],
              [-1.6,2.6],
              [-3.7,1.7],
              [-3.1,0.5],
              [-1.9,0.3],
              [-2.15,-1.7],
              [-0.4,-3],
              [0.4,-2.1],
              [1.6,-2.13]
              ])
    return(points[:,0],points[:,1])

def constellation(n,name):
    if n != 13:
        raise NotImplementedError(f"Constellation has 13 points so n must be 13. You have n={n}")

    if name.lower() == "bear":
        points = np.array([[2,8.5],
                      [7,8.4],
                      [10,6],
                      [14.5,5.1],
                      [14,1],
                      [8.5,1.8],
                      [7,-4.75],
                      [-3,-1.75],
                      [-11,-2],
                      [-12,-7],
                      [-14,3],
                      [-9.1,9.1],
                      [-2.5,6.5]
                      ])
    elif name.lower() == "blacksmith":
        points = np.array([[-4.5,8.5],#
                              [-11,7],#
                              [-10,13],#
                              [-2.25,13],#
                              [4.5,10.5],#
                              [4.4,1.5],#
                              [7.75,-2],#
                              [-4.5,-2.5],#
                              [-3.5,-6],#
                              [5,-7],#
                              [-2.2,-13],#
                              [4.9,-13.5],
                              [-0.5,-0.5]
                              ])
    elif name.lower() == "cat":
            points = np.array([[-9.5,3.5],#
                                  [-4,3],#
                                  [3.5,3.1],#
                                  [5.5,-0.1],#
                                  [8.5,-1.1],#
                                  [13.5,-0.9],#
                                  [4,-4],#
                                  [7,-4.2],#
                                  [5.5,-7.5],#
                                  [1,-0.1],#
                                  [-6,-2.1],#
                                  [-4.5,-6],#
                                  [-14.5,0.5]#
                                  ])

    elif name.lower() == "centaur":#
            points = np.array([[4.5,1],
                                  [5.5,9.5],
                                  [9,13.5],
                                  [10,8.5],
                                  [13.1,2],
                                  [8.5,0.9],
                                  [8.75,-4.5],
                                  [11.5,-6.5],
                                  [6.5,-11],
                                  [-6.5,-6],
                                  [-8.5,-1.5],
                                  [-12.5,-3.75],
                                  [-5,-10]
                                  ])
    elif name.lower() == "cow":#
            points = np.array([[11,-4.5],
                                  [12,-9.5],
                                  [4.5,-4.5],
                                  [1,-4.5],
                                  [-5,-3.5],
                                  [-8.5,2.5],
                                  [-13.75,4.25],
                                  [-13.5,6],
                                  [-11,8],
                                  [-5,6],
                                  [-5,-8.25],
                                  [3,4.5],
                                  [10.75,6],
                                  ])
    elif name.lower() == "crab":#
         points = np.array([[2.5,13.5],
                             [9.5,13.25],
                             [12,11],
                             [14,8],
                             [13,4],
                             [11.5,1.5],
                             [6.5,3],
                             [0.5,1.25],
                             [-4.5,-4.5],
                             [-11.5,-11],
                             [-2,3],
                             [-3,6],
                             [0.5,11.25],
                             ])

    elif name.lower() == "dragon":#
        points = np.array([[-2.25,1.8],
                            [-10.75,-1],
                            [-10.75,2.1],
                            [-6,4],
                            [-3,6.5],
                            [-4.5,10.1],
                            [-8,9],
                            [1,8],
                            [2,11],
                            [8,14],
                            [1,-1.75],
                            [5.25,-8.5],
                            [5.5,-11],
                            ])
    elif name.lower() == "eagle":#
        points = np.array([[-11,3.25],
                            [-8,5.5],
                            [-5,3],
                            [-4.25,1],
                            [-1.5,-0.5],
                            [-0.25,2.5],
                            [-1.25,4],
                            [-0.5,4.75],
                            [-0.75,-0.8],
                            [3.75,-2],
                            [7,-2.5],
                            [8.5,-5],
                            [-5.5,-8.25],
                            ])
    elif name.lower() == "farmer":#
        points = np.array([[-1.5,11.5],#
                            [5.5,7.75],#
                            [10,5],#
                            [11.5,-1],
                            [11,-8.25],
                            [5.25,0.25],
                            [7.25,-9],
                            [1,-11.5],
                            [-3.25,-2.75],
                            [-8.5,-10],
                            [-5.25,3.25],
                            [-12,0],
                            [-11.5,-7.5],
                            ])
    elif name.lower() == "fish":#
            points = np.array([[-13,-3.5],
                                [-7.75,-0.4],
                                [-3.5,0],
                                [-1,3],
                                [5,1.5],
                                [9.5,4.75],
                                [7.75,9],
                                [14,6.75],
                                [8,0.1],
                                [6,-4],
                                [-1,-6],
                                [2.5,-9],
                                [-8.5,-7],
                                ])
    elif name.lower() == "fisherman":#
        points = np.array([[-7,6],
                            [-10,2.1],
                            [-11.75,-5.25],
                            [-6,-6],
                            [-1.5,-9.75],
                            [-4.5,-14.5],
                            [-5.25,-1],
                            [-1.5,2.5],
                            [2,8],
                            [6,12],
                            [10.75,14.5],
                            [8,-1.25],
                            [5.25,-12.5],
                            ])
    elif name.lower() == "harp":#
        points = np.array([[7.75,-12.75],
                            [5.25,-11.25],
                            [2.1,-11.5],
                            [-1,-13],
                            [-4,-11],
                            [-8.5,-2.5],
                            [-8,8],
                            [-3.75,12.5],
                            [3,14.25],
                            [6.25,13],
                            [-0.25,11.25],
                            [-3.25,9.25],
                            [-5.5,7],
                            ])
    elif name.lower() == "horse":#
        points = np.array([[-14,8.5],
                            [-7.5,10],
                            [-6.5,4.5],
                            [-6.5,0.5],
                            [-11.25,-2],
                            [1,-5.75],
                            [2,-11],
                            [4.5,-12.75],
                            [9.75,-4.75],
                            [7.5,-7.25],
                            [10.5,-12],
                            [6.5,1.5],
                            [1.5,1.25],
                            ])
    elif name.lower() == "hunter":#
        points = np.array([[-7.5,-13],
                            [-2,-1.5],
                            [-1.25,6],
                            [0,9.5],
                            [4,5.5],
                            [6.75,13.75],
                            [9.75,10.5],
                            [10.25,7.5],
                            [10.5,5],
                            [6.5,0.5],
                            [2.25,-0.25],
                            [4,-6],
                            [-1,-11],
                            ])
    elif name.lower() == "kraken":#
        points = np.array([[-9,1],
                            [-13,7],
                            [-4.75,5],
                            [-0.25,2.5],
                            [4,2.5],
                            [6,5.5],
                            [11.25,6.75],
                            [-3,-1],
                            [1.75,-1],
                            [3.75,-2.75],
                            [7.25,-1.5],
                            [11,-0.5],
                            [11.5,2.25],
                            ])
    elif name.lower() == "mother":#
        points = np.array([[-2,14],
                            [0.5,10.5],
                            [3,8.25],
                            [6,4.5],
                            [7,1],
                            [11.75,0.25],
                            [4.5,-6],
                            [-3.5,-7],
                            [-5.5,-13],
                            [-2.5,-1.75],
                            [-4.5,2.25],
                            [-3.25,6.25],
                            [-4.5,10],
                            ])
    elif name.lower() == "owl":#
        points = np.array([[-7.5,13.75],
                            [-4,9.5],
                            [-0.5,8.5],
                            [2,5.5],
                            [4.75,1.3],
                            [4,-4],
                            [5.25,-8.25],
                            [-3,-6],
                            [-2,-11],
                            [-3,-13],
                            [-6.5,0.3],
                            [-6.5,6.5],
                            [-9,10],
                            ])
    elif name.lower() == "raven":#
        points = np.array([[5,4],
                            [7.5,2.3],
                            [-1,2.5],
                            [-1,-1.5],
                            [2,-2.3],
                            [-5,-2],
                            [-9,-4.5],
                            [-8,-0.6],
                            [-8.3,4.3],
                            [-9.5,8.5],
                            [-12,8],
                            [-5,7],
                            [0.75,5.5],
                            ])
    elif name.lower() == "serpent":#
            points = np.array([[-9,-5],
                                [-11,-6],
                                [-14,-11],
                                [-11.75,-12.75],
                                [-4.6,-12.5],
                                [2,-7,],
                                [3.5,-5],
                                [5,0.5],
                                [4.3,7.25],
                                [5.5,11.75],
                                [11.5,9.5],
                                [14.5,6.5],
                                [13.25,4.5],
                                ])
    elif name.lower() == "shephard":#
        points = np.array([[-10,-10],
                            [-6.6,5],
                            [-4.75,12.75],
                            [-3.5,5.5],
                            [0.5,7],
                            [6,8.75],
                            [4.25,11.3],
                            [9.5,2.5],
                            [5,-2.3],
                            [5,-14],
                            [-4,-12.5],
                            [-2,-7],
                            [2,-1],
                            ])

    elif name.lower() == "ship":
        points = np.array([[-12.5,4],#
                            [-12,10.5],#
                            [-4.75,11],#
                            [-2.5,4.5],#
                            [2.5,4],#
                            [7.8,3.3],#
                            [0.,0.2],#
                            [9,0.75],#
                            [4,-4],#
                            [8.75,-7.75],
                            [12.5,-10.5],
                            [6,-10],
                            [-2.3,-7.3],
                            ])
    elif name.lower() == "spider":
        points = np.array([[-1.75,-0.75],
                            [-2.25,4.75],
                            [2.5,9.5],
                            [3.5,5.5],
                            [3,-1.75],
                            [3.25,-12],
                            [-0.5,-14.5],
                            [-3,-13.5],
                            [-6,-8],
                            [-6.5,8.5],
                            [-4,14.5],
                            [7,14.5],
                            [11,8.25],
                            ])
    elif name.lower() == "tree":#
        points = np.array([[1,-11.5],
                            [0.75,-3.75],
                            [0.75,-0.75],
                            [-2.5,-0.25],
                            [-6,3.75],
                            [-9.5,6.5],
                            [-4.3,7.25],
                            [-0.25,5],
                            [1.5,11],
                            [3.3,1.3],
                            [5.5,7.25],
                            [9,9.2],
                            [9.4,1.25],
                            ])
    elif name.lower() == "warrior":
        points = np.array([[-8.25,-5.1],
                            [-5,-2.1],
                            [-2,4.25],
                            [-0.5,8.4],
                            [4.5,6.5],
                            [9.5,9],
                            [5.5,11.5],
                            [3,-1.5],
                            [-0.5,-1.5],
                            [5.1,-5.5],
                            [6.3,-14],
                            [-1.25,-7.5],
                            [-4,-11.1],
                            ])
    elif name.lower() == "wolf":
        points = np.array([[-1.75,13.75],
                            [1.25,7],
                            [2.5,3.5],
                            [4.5,-9.5],
                            [9.5,-5.25],
                            [8.75,5.5],
                            [3.75,-11.5],
                            [2.5,-13.75],
                            [-0.5,-13.5],
                            [-3,-10],
                            [-7.25,-11],
                            [-2.5,-1],
                            [-1.5,4],
                            ])
    else:
        raise NotImplementedError(f"{name} is not a constellation")
    return(points[:,0],points[:,1])


def random(n,xmin = -1,xmax = 1,ymin = -1,ymax = 1):
    x = np.random.uniform(xmin,xmax,size = (n))
    y = np.random.uniform(ymin,ymax,size = (n))
    return(x,y)
if __name__ == "__main__":
    print("Hello Nerd!")