from turtle import Turtle, Screen
import random

SCREEN_WIDTH = 500
SCREEN_HEIGHT = 400

OFFSET_X_FROM_EDGE_OF_SCREEN = 20
OFFSET_Y_FROM_OTHER_TURTLES = 20

STARTING_POSITION_X = (-1 * (int(SCREEN_WIDTH / 2)) + OFFSET_X_FROM_EDGE_OF_SCREEN)
STARTING_POSITION_Y = (3 * OFFSET_Y_FROM_OTHER_TURTLES)

# x-axis for the finish line
FINISH_LINE_X = (int(SCREEN_WIDTH / 2)) - OFFSET_X_FROM_EDGE_OF_SCREEN


colors = ["red", "blue", "green", "purple", "yellow", "pink"]
turtles = []

screen = Screen()
screen.setup(width=SCREEN_WIDTH, height=SCREEN_HEIGHT)

# create turtles and place at the starting line
for i in range(0, len(colors)):
    # create the turtle
    t = Turtle("turtle")
    turtles.append(t)

    # move the turtle into position
    t.penup()
    t.color(colors[i])
    t.setpos(STARTING_POSITION_X, STARTING_POSITION_Y - (i * OFFSET_Y_FROM_OTHER_TURTLES))
    t.pendown()

# prompt the user to bet on the winning turtle
user_bet = screen.textinput("Predict winner", f"Which turtle will the race?\n\n{colors}\n\nEnter a color: ")
print(f"Your bet was {user_bet}")

# race the turtles until one of them crosses the finish line
is_there_a_winner = False
are_you_winner = False
while not is_there_a_winner:
    # move each turtle forward by a random amount
    for t in turtles:
        move_foward_by = random.randint(0, 20)
        x_pos = t.xcor()
        y_pos = t.ycor()
        new_x_pos = x_pos + move_foward_by
        t.setpos(new_x_pos, y_pos)

        if new_x_pos >= FINISH_LINE_X:
            is_there_a_winner = True
            are_you_winner = user_bet.lower() == t.pencolor()
            print(f"Winner was {t.pencolor()}")

# display if the user is a winner or not
if are_you_winner:
    print("You win!")
else:
    print("You lost")

screen.exitonclick()