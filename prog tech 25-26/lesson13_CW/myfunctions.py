import turtle
bob = turtle.Turtle()

#triangle

def polygon(sides, distance, color):
    angle = 360/sides
    for times in range(sides):
        bob.forward(distance)
        bob.left(sides)

        
