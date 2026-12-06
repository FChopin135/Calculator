# DISCLAIMER: This application is far from perfect and I have a lot of functionality within it that is not standard practice
# like I don't have multiple files of code for better separation of concerns, I have a mutable global variable, and some
# of the code is probably spaghetti code. (probably most if not all of it tbh.)
# This project was not for practicing best standards, I did not want to get too bogged down in the details, is was basically
# so I could learn the syntax of python at a deeper level and understand how to use tkinter in conjunction with python

# THIS CALCULATOR DOES NOT DEAL WITH:
# user inputs for negative numbers, decimals and if there is a calculation made and it SHOULD be a decimal, it might truncate
# and make it a whole number / integer.

# finished 12/6/26

# This program is a basic calculator that does addition, subtraction, multiplication and division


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

user_number = 0
user_operator = ''

previously_clicked_button = ''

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
    '*': operator.__mul__,
    '/': operator.__truediv__,
    '+': operator.__add__,
    '-': operator.__sub__,
    '=': operator.__eq__
}


#functions

#Clears all the expressions from both the user and the output.
def Clear_Expressions():

    global previously_clicked_button
   
    clear_user()
    clear_output()

    previously_clicked_button = ''
    outputFrame_label.config(text='')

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

    outputFrame_label.config(text='')

# Modifies the output to have the correct formatting. 
def output_number(output_numbers):
    output_numbers = str(output_numbers[0:]).replace(' ', '')
    output_numbers = str(output_numbers[0:]).replace(',', '')
    output_numbers = str(output_numbers[0:]).replace('[', '')
    output_numbers = str(output_numbers[0:]).replace(']', '')

    outputFrame_label.config(text=str(output_numbers[0:]))

# Will calculate a smaller expression within the user_expressions list and basically start actually calculating the
# numbers in order of operations (pemdas)
def calculate_tidbit_expression(list, index_current):
    
    if index_current - 1 < 0 or index_current + 1 > len(list) - 1:
        Clear_Expressions()
        return False
    
    if isinstance(list[index_current - 1], int | float) and isinstance(list[index_current + 1], int | float):
        operation = math_operators[list[index_current]]
        
        tidbit_result = operation(int(list[index_current - 1]), int(list[index_current + 1]))
        del list[index_current:index_current + 2]
        list[index_current - 1] = tidbit_result
        return tidbit_result
    else:
        return False
        
# goes through the order of operations and will go throughout the expression list and check for any addition or subtraction
# and calculate for any that it sees in the order they come up. 
# EX 4 + 5 + 2 * 10 / 4 * 5 = 4 + 5 + 20 / 4 * 5 = 4 + 5 + 5 * 5 = 4 + 5 + 25 = 9 + 25 = [34]
def consolidate_add_sub(user_expressions, expression_length):
    
    index = 0

    while index < expression_length - 1:
        if user_expressions == []:
            break
        if user_expressions[index] == '+' or user_expressions[index] == '-':
            
            tidbit_result = calculate_tidbit_expression(user_expressions, index)
            expression_length = len(user_expressions)
        else:
            index += 1

# goes through the order of operations and will go throughout the expression list and check for any multiplication or division
# and calculate for any that it sees in the order they come up. 
# EX 4 + 5 + 2 * 10 / 4 * 5 = 4 + 5 + 20 / 4 * 5 = 4 + 5 + 5 * 5 = [4 + 5 + 25]
def consolidate_mul_div(user_expressions, expression_length):
    
    index = 0

    while index < expression_length - 1:
        if user_expressions[index] == '*' or user_expressions[index] == '/':
            
            tidbit_result = calculate_tidbit_expression(user_expressions, index)
            expression_length = len(user_expressions)
        else:
            index += 1

# This will check for the order of pemdas and re-order the user-expressions so everything is within PEMDAS order.
def check_pemdas(user_expressions):

    result = ''
    index = 0
    expression_length = len(user_expressions)

    consolidate_mul_div(user_expressions, expression_length)

    expression_length = len(user_expressions)

    if expression_length > 1:
        consolidate_add_sub(user_expressions, expression_length)

    result = user_expressions
    return result

# Calculates the result when the user clicks the equals button.
def calculate_result(user_expressions): 

    # Variables
    index = 0
    result = ''
    expression_list_limit = len(user_expressions)
    
    try:
        result = check_pemdas(user_expressions)
        return result
    except ZeroDivisionError:
        result = 'Undefined'
        return result

# Activates all the logic when a number button is clicked
def Clicked_Number(clicked_button):

    global previously_clicked_button
    clicked_button_text = clicked_button.cget('text')
    output_label_text = outputFrame_label.cget('text')
    
    if previously_clicked_button == '=' or output_label_text == '0' and str(clicked_button_text) == output_label_text:
        Clear_Expressions()
        previously_clicked_button = ''
    else:
        user_expressions.append(clicked_button.cget('text'))

        previous_index = check_previous_index(user_expressions)

        output_expressions.append(clicked_button.cget('text'))
        user_numbers.append(clicked_button.cget('text'))
        output_numbers.append(clicked_button.cget('text'))

        output_number(output_numbers[0:])
        
        if isinstance(previous_index, int) or isinstance(previous_index, float):
            user_expressions[len(user_expressions) - 2] = int(outputFrame_label.cget('text'))
            user_expressions.pop()

        previously_clicked_button = clicked_button.cget('text')

    if is_first_expression_zero(user_expressions):
        Clear_Expressions()
        previously_clicked_button = ''        

# Activates all the logic when an operator is clicked.
def Clicked_Operator(clicked_button):
    
    # So when an operator is clicked, it will make sure that the expression does not double up on operators to ensure everything works
    # the way intended.
    
    global previously_clicked_button

    if previously_clicked_button == '=':
        Clear_Expressions()
    else:
        output_expressions.append(clicked_button.cget('text'))

        user_operators.append(clicked_button.cget('text'))
        output_operators.append(clicked_button.cget('text'))

        operator = get_operator(clicked_button.cget('text'))

        is_operator = is_button_operator(operator)
        is_assignment_operator = is_button_assignment_operator(operator)

        if is_operator and is_assignment_operator:
            
            result = calculate_result(user_expressions)

            outputFrame_label.config(text=result)

        elif is_operator:
            user_expressions.append(clicked_button.cget('text'))
            previous_index = check_previous_index(user_expressions)
            is_previous_item_operator = is_button_operator(previous_index)
            if is_previous_item_operator:
                user_expressions.pop()
                output_expressions.pop()
                user_operators.pop()
                output_operators.pop()
            else:
                clear_output()

    previously_clicked_button = clicked_button.cget('text')

# Creates all the ExpressionButtons.
def Create_ExpressionButtons():

    Create_ButtonNumbers(10)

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

# checks to see if the first button that was pressed is a zero
def is_first_expression_zero(list):
    
    if list != []:
        if list[0] == 0:
            return True
        else:
            return False
    return False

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

# checks and returns what the value is of the index previously created was.    
def check_previous_index(list):
    previous_index = (len(list) - 2) # second to last item in list.
    
    if previous_index >= 0:
        return list[previous_index]




# UI related functions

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
outputFrame_label = tk.Label(calculator_outputFrame, text='0', font=('Arial', 14), anchor='e')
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