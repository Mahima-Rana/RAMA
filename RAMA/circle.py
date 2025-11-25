import matplotlib.pyplot as plt

def midpoint_circle(xc, yc, r):
    x = 0
    y = r
    p = 1 - r   # initial decision parameter

    X = []  # store all points for plotting
    Y = []

    while x <= y:
        # 8 symmetric points
        X.extend([ xc + x, xc - x, xc + x, xc - x, xc + y, xc - y, xc + y, xc - y ])
        Y.extend([ yc + y, yc + y, yc - y, yc - y, yc + x, yc + x, yc - x, yc - x ])
        
        x += 1
        
        if p < 0:
            p = p + 2*x + 1
        else:
            y -= 1
            p = p + 2*(x - y) + 1

    return X, Y

# main program
xc = 0
yc = 0
r = 20

X, Y = midpoint_circle(xc, yc, r)

plt.scatter(X, Y)
plt.gca().set_aspect("equal")
plt.title("Midpoint Circle Algorithm")
plt.show()
