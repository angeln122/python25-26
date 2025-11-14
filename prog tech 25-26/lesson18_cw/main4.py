from myfunction import *

bob.speed(0)
bob.width(1)
turtle.colormode(255)
'''
# gradient design 1
for times in range( 256 ):
  c = ( 0, times, 0 )
  polygon(4, 100, c )
  bob.left(3)
  bob.forward(5)


# gradient design 2
for times in range( 256 ):
  c = ( times, 0, 0 )
  polygon(3, 255 - times, c )
  bob.forward(10)
  bob.left(10)



# gradient design 3
turtle.bgcolor("black")
for times in range( 256 ):
  c = ( times, 0, 255 - times )
  bob.color("yellow", c)
  polygon(5, 40, c )
  bob.forward(times)
  bob.left(25)

bob.speed(0)

'''
#flower1(-100, 20, 30, "red", "green")
flower2(0,0,"red",40)


bob.pensize(5)
flower2(0,0,"red",40)
bob.pensize(2)
flower2(0,0,"yellow",40)
flower2(0,0,"cyan",40)
flower2(0,0,"blue",40)
flower2(0,0,"green",40)
flower(0,0,"pink",40)
flower(0,0,"magenta",40)


#stick("red")

#for times in range(3):
  #tree1(-400 + times * 300, -100)
  #tree2(-250 + times * 300, -100)

#sun(300,300)

