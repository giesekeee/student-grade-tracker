# Student Grade Tracker
# ---------------------
# 1. Course name
# 2. Course nickname
# 3. Grade percentage
# 4. Create / Edit / View / Remove Classes
# 5. GPA Average


# IMPORTS
import math

# PRIMARY FUNCTIONS
def main():
   while True:
        print()
        print(bold('Student Grade Tracker'))
        print('Select:')
        print('A) Create')
        print('B) Edit')
        print('C) View')
        print('D) Exit') # add 'remove class' choice as D, move 'exit' to E
        print()
        
        menu_selection = input('Selection: ').upper()
        print()
        if menu_selection == 'A':
            create_class()
        elif menu_selection == 'B':
            edit_classes()
        elif menu_selection == 'C':
            view_classes()
        elif menu_selection == 'D':
            print('Are you sure you want to exit? (Y/N)')
            exit_choice = input('Selection: ').upper()
            if exit_choice == 'Y':
                print()
                print('Thank you, goodbye!')
                print()
                break
            elif exit_choice == 'N':
                continue
            else:
                clear('Please type Y/N to select options')
        else:
            clear('Please type A/B/C/D to select options')

def create_class():
    '''
    Adding a class to the student roster
    '''
    clear()

    print(bold('Class Creation, Format is as follows:'))
    print('Course name: CSCI-101')
    print('Course nickname: Python')
    print('Grade percentage: 95.25')
    print()
    name = input('Course name: ')
    nname = input('Course nickname: ')
    while True:
        try:
            grade = float(input('Grade percentage: '))
            if grade < 0:
                print()
                print('Must be a positive number')
                continue
            else:
                break
        except ValueError:
            print('Enter a valid number')

    with open('Student.txt', 'a') as f:
        f.write(f'{name}|{nname}|{grade}\n')

    print()
    clear()

def edit_classes(): # this still needs worked on; looping through the classes then their attributes to choose what to edit, then changing that value
    '''
    Editing a previously added class
    '''
    clear()

    print(bold('Class Editing:'))
    print('What class would you like to edit?')
    print()
    
    view_classes()

def view_classes():
    '''
    Printing out the classes
    '''
    clear()

    print(bold('Current Classes:'))
    print(f'{'Name:':<15}{'Nickname:':<20}{'Grade:':<15}')
    
    classes_list = []
    with open('Student.txt', 'r') as f:
        lines = f.readlines()
        
        if not lines:
            print()
            print('No classes found, would you like to create a new class? (Y/N)')
            create_new = input('Selection: ').upper()

            if create_new == 'Y':
                clear()
                create_class()

            clear()
            return

        for line in lines:
            parts = line.strip().rstrip('\n').split('|')
            print(f'{parts[0]:<15}{parts[1]:<20}{parts[2]:<15}')
            
            grade = math.floor(float(parts[2]) + .5)
            classes_list.append(grade)
        
        print(f'GPA: {gpa_calculator(classes_list):.2f}')

    print()
    clear()

# HELPER FUNCTIONS
def gpa_calculator(grades):
    gpa_sum = 0
    for i in list:
        if i >= 89.5: # A
            gpa_num = 4
        elif 79.5 <= i <= 89.49: # B
            gpa_num = 3
        elif 69.5 <= i <= 79.49: # C
            gpa_num = 2
        elif 59.5 <= i <= 69.49: # D
            gpa_num = 1
        else: # F
            gpa_num = 0

        gpa_sum += gpa_num

    return gpa_sum / len(grades)

def clear(prompt=''):
    if prompt:
        print(prompt)

    input('Press enter to continue')
    print('\033[H\033[J')

def bold(text):
    return f'\033[1m{text}\033[0m'

# MAIN
print('\033[H\033[J')
main()


# Where did I leave off?
# ----------------------
# Finished GPA calculator and formatting
# Need to complete Edit and begin Remove
