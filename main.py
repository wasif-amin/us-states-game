import turtle
import pandas
states_data = pandas.read_csv("50_states.csv")
all_states = states_data.state.to_list()
guessed_states = []

screen = turtle.Screen()
screen.title("U.S states game")
image = "blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)
game = True
while game:
    state = screen.textinput(title=f"{len(guessed_states)}/50 states correct", prompt="enter a state:").title()
    if state in all_states:
        guessed_states.append(state)
        chosen_state = states_data[states_data.state == state]
        state_x = chosen_state.x.iloc[0]
        state_y = chosen_state.y.iloc[0]
        state_on_map = turtle.Turtle()
        state_on_map.penup()
        state_on_map.hideturtle()
        state_on_map.goto(state_x, state_y)
        state_on_map.write(state)
    elif state == "Done":
            game = False
            print(f"you got {len(guessed_states)}/50 states")
            states_to_learn  = [state for state in all_states if state not in guessed_states]
            print(states_to_learn)
            # states_to_learn = []
            # for remaining_state in all_states:
            #     if remaining_state not in guessed_states:
            #         states_to_learn.append(remaining_state)
            # data = pandas.DataFrame(states_to_learn)
            # data.to_csv("states_to_learn.csv")
    else:
        print("not a valid state")

# def get_mouse_click_coor(x, y):
#     print(x, y)
#
# turtle.onscreenclick(get_mouse_click_coor)

turtle.mainloop()
