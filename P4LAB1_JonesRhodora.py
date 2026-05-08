#Rhodora Jones
#April 26 2026
#P$LAB!
#Use turtle loops to draw a square and a triangle

#Import the Library
import turtle


#Create the turtle window and drawing object 
win = turtle.Screen()
pen = turtle.Turtle()
 
#Set turtle options

pen.pensize(5)
pen.pencolor("pink")
pen.shape("arrow")

# Code to draw the shapes
for side in range (4):
    pen.forward(100)
    pen.left(90)



# While loop that executes 3 times
sides = 3

while sides > 0 :
    pen.forward(100)
    pen.left(120)

    
# Wait for user to close window
win.mainloop()

