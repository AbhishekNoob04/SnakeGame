import turtle
import random
import time
bodies=[]
delay=0.1
sc=0;
hs=0;
#creating screen
s=turtle.Screen()
s.title("snake game")
s.bgcolor("yellow")
s.setup(width=600,height=600)
#creating a head
head=turtle.Turtle()
head.speed(0)
head.shape("square")
head.color("blue")
head.fillcolor("red")
head.penup()
head.goto(0,0)
head.direction="stop"
#creating food for snake
food=turtle.Turtle()
food.speed(0)
food.shape("circle")
food.color("red")
food.fillcolor("blue")
food.penup()
food.ht()
food.goto(150,111)
food.st()
#creating score board
sb=turtle.Turtle()
sb.shape("square")
sb.penup()
sb.ht()
sb.goto(-250,250)
sb.write("score:0 | Hs:0" )
#creating function for moving in all directions
def moveup():
    if head.direction!="down":
       head.direction="up"
def movedown():
    if head.direction!="up":
       head.direction="down"    
def moveleft():
    if head.direction!="right":
       head.direction="left"
def moveright():
    if head.direction!="left":
       head.direction="right"
def movestop():
    head.direction="stop"  
def move():
    if head.direction=="up":
       y=head.ycor()
       head.sety(y+20)  
    if head.direction=="left":
       x=head.xcor()
       head.setx(x-20) 
    if head.direction=="down":
       y=head.ycor()
       head.sety(y-20)
    if head.direction=="right":
       x=head.xcor()
       head.setx(x+20) 
#event handling
s.listen()
s.onkey(moveup,"Up")
s.onkey(movedown,"Down")
s.onkey(moveleft,"Left")
s.onkey(moveright,"Right")
s.onkey(movestop,"space")
#main loop
while True:
    s.update() #to update the screen
    if head.xcor()>290:
       head.setx(-290)
    if head.xcor()<-290:
       head.setx(290)
    if head.ycor()>290:
       head.sety(-290)
    if head.ycor()<-290:
       head.sety(290)  
    #check collision with food
    if head.distance(food)<20:
        x=random.randint(-290,290)        
        y=random.randint(-290,290)
        food.goto(x,y)
        #increase size of snake
        body=turtle.Turtle()
        body.speed(0)
        body.penup()
        body.shape("square")
        body.color("red")
        bodies.append(body)
        sc=sc+100 #increase score
        delay=delay-0.01
        if sc>hs:
            hs=sc
        sb.clear()
        sb.write("score:{}| highest score: {}".format(sc,hs))
#move snake body
    for i in range(len(bodies)-1,0,-1):
        x=bodies[i-1].xcor()
        y=bodies[i-1].ycor()
        bodies[i].goto(x,y)
    if len(bodies)>0:
      x=head.xcor()
      y=head.ycor()
      bodies[0].goto(x,y)
    move()    
#check collision with snake body
    for body in bodies:
     if body.distance(head) < 20:   
        time.sleep(0.50)
        head.goto(0,0)
        head.direction="stop"
        #hide bodies
        for body in bodies:
            body.ht()
            bodies.clear()
            sc=0;
            delay=0.1
            sb.clear()
            sb.write("score:{} | highest:{}".format(sc,hs))   
            time.sleep(delay)
s.mainloop()            