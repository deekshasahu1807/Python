import turtle
import pandas

screen = turtle.Screen()
screen.title("U.S. State Game")

image = "blank_states_img.gif"
screen.addshape(image)

turtle.shape(image)

# def get_mouse_click_cord(x, y):
#     print(x,y)
#
# turtle.onscreenclick(get_mouse_click_cord)
# turtle.mainloop()

# Instead of the above code, we can directly read from the csv file
data = pandas.read_csv("50_states.csv")
all_states_data = data.state.to_list()
print(all_states_data)
score = 0
correct_guesses = []
title="Guess the state"

#  Use a loop to allow the user to keep guessing
while len(correct_guesses) < 50:
    # Convert to Title case
    answer_state = screen.textinput(title=title, prompt="What's another state name?").title()

    # If user wants to exit the game
    if answer_state == "Exit":
        # Once user exits the game, store all the missing states in a CSV
        # missing_states = {
        #     "states": []
        # }
        # for state in all_states_data:
        #     if state not in correct_guesses:
        #         missing_states['states'].append(state)

        # Use List Comprehension instead of above code
        missing_states = [state for state in all_states_data if state not in correct_guesses]

        missing_states_data = pandas.DataFrame(missing_states)
        missing_states_data.to_csv("missing_states.csv")
        print(missing_states_data)
        break

    # Check if the guessed state is among the 50 states
    if answer_state in all_states_data:
        state_turtle = turtle.Turtle()
        state_turtle.hideturtle()
        state_turtle.penup()
        guessed_state = data[data.state == answer_state]

        # Write correct guesses onto the map
        state_turtle.goto(guessed_state.x.item(), guessed_state.y.item())
        state_turtle.write(guessed_state.state.item())

        correct_guesses.append(answer_state)
        score += 1
        title = f"{score}/50 States Correct"

# I am going to comment this; Reason: Once clicked on the screen it will close the screen, so I am using instead turtle.mainloop()
# screen.exitonclick()