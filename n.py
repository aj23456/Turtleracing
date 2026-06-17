import turtle
import random
import time
HEIGHT=400
WIDTH=400
colur=["red","blue","green","yellow","black","orange","pink","brown","purple"]
def number_players():
  racer=0
  while True:

    number_p=input("enter number of plyers between 2-8:")
    if number_p.isdigit():
      if 2<=int(number_p)<=8:
        racer=int(number_p)
        return racer
      else:
        print("enter integer between 2 and 8")

    else:
      print("enter integer ")
p=number_players()
print(p)
random.shuffle(colur)
cour=colur[:p]
def create_turtle(cour):
  turle=[]
  space=WIDTH//(len(cour)+1)
  for i,col in  enumerate(cour):
    racer=turtle.Turtle()
    racer.color(col)
    racer.shape("turtle")
    racer.left(90)
    racer.penup()
    racer.setposition(-WIDTH//2 + (i+1)*space,-HEIGHT//2)
    racer.pendown()
    turle.append(racer)
  return turle
def racer_win(cour):
  turles=create_turtle(cour)
  
  while True:
    for racer in turles:
      distance=random.randrange(1,15)
      racer.forward(distance)
      turtle.Screen().update()
      time.sleep(1)
      x,y=racer.pos()
      if y>=HEIGHT//2-20:
        return cour[turles.index(racer)]
def screen_size():
  screen=turtle.Screen()
  screen.setup(WIDTH,HEIGHT)
  screen.title("turtle racing")
  screen.tracer(0) 
screen_size()
winner=racer_win(cour)
turtle.Screen().tracer(1)
print(winner)
turtle.exitonclick()
