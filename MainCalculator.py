#This program is a basic calculator that does addition, subtraction, multiplication and division

# The user will also have a list that adds all the expressions they have in the exact order: user_expressions
# So each user will have their numbers: user_numbers.
# Each user will have an operator: user_operators.
# The label of the calculator is the Output, so output can act as an actor, therefore: output_numbers
# Then the label will have: output_operators
# The user_expressions will be added into the outputs in the order they were chosen.

# When the clear button is activated, everything gets cleared to their defult state: ClearExpressions()
# 
# I need to figure out a way to take all the user_numbers, all the user_operators(tanget, thinking... user_numbers and user_operators will have their own individual array. The array
# needs to)


#Imports
import tkinter as tk
import operator

# Root GUI
root = tk.Tk()
root.title('Calculator V1')
root.geometry('430x610') 

#Variables
button_width = 7
button_height = 4

xPadding = 9
yPadding = 14

outputframe_height = 50

# Variables

user_expression = ''
user_number = 0
user_operator = ''

# User related data
user_expressions = []
user_numbers = []
user_operators = []


# Output related data
output_expressions = []
output_numbers = []
output_operators = []

# Button related data
button_numbers = []
button_operators = []

# Operator related data
math_operators = {
    '+': operator.__add__,
    '-': operator.__sub__,
    '*': operator.__mul__,
    '/': operator.__truediv__,
    '=': operator.__eq__
}


#functions

#Clears all the expressions from both the user and the output.
def Clear_Expressions():
   
    clear_user()
    clear_output()

    outputFrame_label.config(text=0)

# Clears the expressions within the user
def clear_user():

    user_expressions.clear()
    user_numbers.clear()
    user_operators.clear()

# Clears the expressions within the output
def clear_output():

    output_expressions.clear()
    output_numbers.clear()
    output_operators.clear()

    outputFrame_label.config(text=0)

# Modifies the output to have the correct formatting. 
def output_number(output_numbers):
    output_numbers = str(output_numbers[0:]).replace(' ', '')
    output_numbers = str(output_numbers[0:]).replace(',', '')
    output_numbers = str(output_numbers[0:]).replace('[', '')
    output_numbers = str(output_numbers[0:]).replace(']', '')

    outputFrame_label.config(text=str(output_numbers[0:]))

# Calculates the result when the user clicks the equals button.
def calculate_result(user_expressions): 

    # Variables
    index = 0
    result = 0
    expression_list_limit = len(user_expressions)
    

    while index < expression_list_limit:
        
        user_operator = validate_operator(user_expressions[index])
        
        if user_operator != None:
            operation = math_operators[user_operator]

        if is_button_operator(user_operator):
            result = operation(int(user_expressions[index - 1]), int(user_expressions[index + 1]))
            del user_expressions[:3]
            user_expressions.insert(0, result)
            expression_list_limit -= 2
            index -= 1
        else:
            index += 1

    #print(result)
    Clear_Expressions()
    return result

# Activates when a number button is clicked
def Clicked_Number(clicked_button):
    
    output_expressions.append(clicked_button.cget('text'))

    user_numbers.append(clicked_button.cget('text'))
    output_numbers.append(clicked_button.cget('text'))

    output_number(output_numbers[0:])

    #print(user_numbers)
    #print(user_expressions)

# Activates when an operator is clicked.
def Clicked_Operator(clicked_button):
    
    output_expressions.append(clicked_button.cget('text'))

    user_operators.append(clicked_button.cget('text'))
    output_operators.append(clicked_button.cget('text'))

    operator = get_operator(clicked_button.cget('text'))

    is_operator = is_button_operator(operator)
    is_assignment_operator = is_button_assignment_operator(operator)

    if is_operator and is_assignment_operator:

        user_expressions.append(outputFrame_label.cget('text'))
        result = calculate_result(user_expressions)
        Clear_Expressions()
        outputFrame_label.config(text=result)    
    elif is_operator:
        user_expressions.append(outputFrame_label.cget('text'))
        clear_output()
    else:
        print('Something went wrong')

    if is_assignment_operator == False:
        user_expressions.append(clicked_button.cget('text'))

    
    #print(user_expressions)


# Creates all the ExpressionButtons.
def Create_ExpressionButtons():

    Create_ButtonNumbers(10)
    Create_ButtonOperators()

#getters

# Gets button_number
def get_button_number(button_number):

    if is_button_number_10(button_number):
        return 0 
    return button_number

# Gets button_grid_position
def get_button_grid_position(button_grid_position):
    return button_grid_position

# Gets operator
def get_operator(operator):
    return operator


#setters

# Sets button_grid_position
def set_button_grid_position(button_grid_position):
    
    if (button_grid_position[1] + 1) % 3 == 0:
        button_grid_position[0] += 1
        button_grid_position[1] = 0
    elif button_grid_position[0] == 3 and button_grid_position[1] == 0:
        button_grid_position[1] = 1
    else:
        button_grid_position[1] += 1

    get_button_grid_position(button_grid_position)


# Sets button_number
def set_button_number(button_number):

    if is_button_number_10(button_number):
        button_number = 0
    else:
        button_number = button_number

    button_number = get_button_number(button_number)


#validation

# checks to see if the number is 10
def is_button_number_10(button_number):
    if button_number == 10:
        return True
    else:
        return False

# Checks to see if the button is an operator button
def is_button_operator(operator):
    if isinstance(operator, str):
        return True
    else:
        return False

# Checks to see if the button is an = sign
def is_button_assignment_operator(operator):
    if operator == '=':
        return True
    else:
        return False

# Checks to make sure the operator exists
def validate_operator(user_operator):
    for operator, operator_value in math_operators.items():
        if operator == user_operator:
            return user_operator
        
        

# other functions

# creates a new grid position state so that a number can be populated
def create_button_position(button_grid_position, button_number):

    button_number = get_button_number(button_number)

    set_button_number(button_number)
    set_button_grid_position(button_grid_position)


# Creates the NumberButtons object. button_number: The amount of buttons put on the screen.
def Create_ButtonNumbers(button_amount):
    # Variables
    button_grid_position = [0, 0]
    button_number = 0

    # Object Variables
    for index in range(button_amount):     

        button_number = (index + 1)

        if is_button_number_10(button_number):
            create_button_position(button_grid_position, button_number)

        button_number = get_button_number(button_number)


        Button = tk.Button(calculator_buttonframe, text=button_number, font=('Arial', 14), width=button_width, height=button_height)

        Button.grid(row=button_grid_position[0], column=button_grid_position[1], padx=xPadding, pady=yPadding)       
        Button.config(command=lambda b=Button: Clicked_Number(b))

        
        create_button_position(button_grid_position, button_number)
        button_grid_position = get_button_grid_position(button_grid_position)


# Will be used later to iterate on static code.
def Create_ButtonOperators():
    pass

# Frame for the calculator output label to exist inside of
calculator_outputFrame = tk.Frame(root, bg="#8A8A8A", height=outputframe_height)
calculator_outputFrame.pack_propagate(False)
calculator_outputFrame.pack(fill='x', padx=5, pady=(10, 1))

# Frame for the calculator buttons to exist inside of
calculator_buttonframe = tk.Frame(root, bg="#8A8A8A", height=(600 - outputframe_height))
calculator_buttonframe.pack_propagate(False)
calculator_buttonframe.grid_propagate(False)
calculator_buttonframe.pack(fill='x', padx=5, pady=(1, 10))

# The output label for calculating the answer
outputFrame_label = tk.Label(calculator_outputFrame, text=0, font=('Arial', 14), anchor='e')
outputFrame_label.pack(fill='both', pady=10, padx=10)

# This will create all of the number buttons that exist on the calculator
Create_ExpressionButtons()


# All the operator buttons
# =, +, -, *, /
button_equals = tk.Button(calculator_buttonframe, text='=', font=('Arial', 14), width=button_width, height=button_height)
button_addition = tk.Button(calculator_buttonframe, text='+', font=('Arial', 14), width=button_width, height=button_height)
button_subtraction = tk.Button(calculator_buttonframe, text='-', font=('Arial', 14), width=button_width, height=button_height)
button_multiplication = tk.Button(calculator_buttonframe, text='*', font=('Arial', 14), width=button_width, height=button_height)
button_division = tk.Button(calculator_buttonframe, text='/', font=('Arial', 14), width=button_width, height=button_height)
button_clear = tk.Button(calculator_buttonframe, text='C', font=('Arial', 14), width=button_width, height=button_height)

button_equals.grid(row=3, column=2, padx=xPadding, pady=yPadding)
button_addition.grid(row=0, column=4, padx=xPadding, pady=yPadding)
button_subtraction.grid(row=1, column=4, padx=xPadding, pady=yPadding)
button_multiplication.grid(row=2, column=4, padx=xPadding, pady=yPadding)
button_division.grid(row=3, column=4, padx=xPadding, pady=yPadding)
button_clear.grid(row=3, column=0, padx=xPadding, pady=yPadding)


# Operator Events
button_equals.config(command=lambda b=button_equals: Clicked_Operator(b))
button_addition.config(command=lambda b=button_addition: Clicked_Operator(b))
button_subtraction.config(command=lambda b=button_subtraction: Clicked_Operator(b))
button_multiplication.config(command=lambda b=button_multiplication: Clicked_Operator(b))
button_division.config(command=lambda b=button_division: Clicked_Operator(b))
button_clear.config(command=lambda: Clear_Expressions())
    
#main application loop
root.mainloop()