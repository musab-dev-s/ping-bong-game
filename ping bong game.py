import turtle

#setup windows
window = turtle.Screen()
window.title("ping bong game by mosab saif")
window.bgcolor(.1,.1,.1)
window.setup(width = 800, height = 600)
window.tracer(0)

#ball
ball = turtle.Turtle()
ball.speed(0)
ball.shape("square")
ball.color("white")
 
# default size
ball.shapesize(stretch_len= 1, stretch_wid= 1)
ball.goto(x =0, y =0)
ball.penup()

# center line

center = turtle.Turtle()
center.speed(0)
center.shape("square")
center.color("white")

# default size
center.shapesize(stretch_len= .1, stretch_wid= 25)
center.penup()
ball_dx, ball_dy = 1, 1
ball_speed = .2

# player1
player_1 = turtle.Turtle()
player_1.speed(0)
player_1.shape("square")
player_1.color("red")
player_1.shapesize(stretch_len= 1, stretch_wid= 5)
player_1.penup()
player_1.goto(x= -350, y= 0)


# player_2
player_2 = turtle.Turtle()
player_2.speed(0)
player_2.shape("square")
player_2.color("blue")
player_2.shapesize(stretch_len= 1, stretch_wid= 5)
player_2.penup()
player_2.goto(x= 350, y= 0)


# score
score = turtle.Turtle()
score.speed(0)
score.color("white")
score.goto(x= 0, y= 260)
score.penup()
score.write("player_1 : 0, player_2 : 0", align= "center", font= ("courier",14, "normal" ))
score.hideturtle()
p1_score, p2_score = 0, 0
# motion
player_speed = 20
def p1_move_up():
    player_1.sety(player_1.ycor() + player_speed)

def p1_move_down():
    player_1.sety(player_1.ycor() - player_speed)

def p2_move_up():
    player_2.sety(player_2.ycor() + player_speed)

def p2_move_down():
    player_2.sety(player_2.ycor() - player_speed)            

window.listen()
window.onkeypress(p1_move_up, "w")
window.onkeypress(p1_move_down, "s")
window.onkeypress(p2_move_up, "Up")
window.onkeypress(p2_move_down, "Down")
# game loop
while True:
    window.update()

    #ball movement
    ball.setx(ball.xcor() + (ball_dx * ball_speed))
    ball.sety(ball.ycor() + (ball_dy * ball_speed))

    # ball borders collisions
    if(ball.ycor() > 290):
        ball.sety(290)
        ball_dy *= -1

    if(ball.ycor() < -290):
        ball.sety(-290)
        ball_dy *= -1
    
    if ball.xcor() < -340 and ball.xcor() < -350 and ball.ycor() > (player_1.ycor() - 60) and ball.ycor() < (player_1.ycor()+ 60):
        ball.setx(-340)
        ball_dx *= -1

    
    if ball.xcor() > 340 and ball.xcor() > 350 and ball.ycor() > (player_2.ycor() - 60) and ball.ycor() < (player_2.ycor()+ 60):
        ball.setx(340)
        ball_dx *= -1

    #score handling
    if (ball.xcor() > 390):
        ball.goto(0, 0)
        ball_dx *= -1
        score.clear()
        p1_score += 1
        score.write(f"player_1 : {p1_score}, player_2 : {p2_score}", align= "center", font= ("courier",14, "normal" ))


    if (ball.xcor() < -390):
        ball.goto(0, 0)
        ball_dx *= -1
        score.clear()
        p2_score +=1
        score.write(f"player_1 : {p1_score}, player_2 : {p2_score}", align= "center", font= ("courier",14, "normal" ))      
    
