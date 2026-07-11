 # Your Name: Antony Abraham
 # Date: 10 JULY 2026
 # Assignment Name: P4HW2
 # A brief description of the project: Assignment assess student ability to edit and enhance exiting programs. The program however will calculate gross pay for multiple 
 # employees, determined by user, and also calculates total amount paid for overtime, total amount paid for regular pay and total amount paid for all employees.


#Instructions 
#Asks the user employee name
#Enter user pay rate and hours worked
#Calculate overpay and regular pay. Store these values in variables, at the end of the program you will display overtime total, regular pay total, gross pay total, and number of employees entered
#Ask user to enter another employee's name to calculate salary for or "Done" to terminate program. Note we are using sentinels here.
#When user chooses to stop entering employee information , display results as shown in image below.
#THE PROGRAM ONLY TERMINATES IF THE USER ENTERS "Done" for employee name.


again = "y"
employee_entries = 0
total_Overtime = 0
total_RegPay = 0
total_GrossPay = 0

while again == "y":
    employee = input("Enter an Employee's name or 'Done' to terminate: ")
    

    if employee == "Done":
        break
    else:

        #Asks the user to enter name of employee and assign this input to the employee variable
        #Ask user to enter number of hours the employee worked this week and assign this value to the hours variable
        hours = float(input(f"How many hours did {employee} work: ")) 

        #Ask user to enter employee's pay rate and assign this value to the pay_rate variable
        pay_rate = float(input(f"What is {employee}'s pay rate: "))


        # create tabular divider
        sym = '-'
        line = sym * 50
        footer = sym * 37

        print(sym * 50)
        print(f'{"Employee name: ":<15}{employee}\n')

        print(f'{"Hours Worked":<20}{"Pay Rate":<20}{"OverTime":<20}{"OverTime Pay":<20}{"RegHour Pay":<20}{"Gross Pay":<20}') 
        print(sym * 125)

        #The employee should receive 1.5 times their normal pay rate for any overtime hours worked.
        overtime_rate = float(pay_rate * 1.5)

        #Evaluate if employee has worked overtime (more than 40 hours). If yes, calculate the amount owed to employee for overtime hours

        if hours > 40:
            overtime = hours - 40
            regHour = hours - overtime
            
            #calculate pay
            overtime_pay = overtime * overtime_rate
            reg_pay = regHour * pay_rate #Calculate amount employee should be paid for regular hours worked.
            
            total_Overtime += overtime_pay
            total_RegPay += reg_pay
            total_GrossPay += overtime_pay + reg_pay

            
            #Display gross pay (total amount that should be paid to employee)
            #The program is to display the following (Employee name, pay rate, number of hours worked, overtime hours, overtime pay, pay for regular hours and gross pay).
            print(f'{hours:<20}{pay_rate:<20}{overtime:<20}{"$"}{overtime_pay:<20.2f}{"$"}{reg_pay:<20.2f}{"$"}{overtime_pay + reg_pay:<20.2f}\n') 

        else: 
            overtime = 0
            reg_pay = hours * pay_rate #Calculate amount employee should be paid for regular hours worked.
            overtime_pay = 0

            #Display gross pay (total amount that should be paid to employee)
            #The program is to display the following (Employee name, pay rate, number of hours worked, overtime hours, overtime pay, pay for regular hours and gross pay).
            print(f'{hours:<20}{pay_rate:<20}{overtime:<20}{"$"}{overtime_pay:<20.2f}{"$"}{reg_pay:<20.2f}{"$"}{overtime_pay + reg_pay:<20.2f}\n')

            total_RegPay += reg_pay
            total_GrossPay += overtime_pay + reg_pay


        # This asks the user if they wish to continue entering employee's name and data.
        again = input("Do you want to continue? (y/n): ").lower()


# This section of code displays the total number of employees entered, total overtime pay, total regular pay, and total gross pay for all employees entered.
        employee_entries += 1

        print(f'\n{"Total number of employee's entered: ":<15}{employee_entries}')
        print(f'{"Total amount paid for overtime: ":<15}{"$"}{total_Overtime:<20.2f}')
        print(f'{"Total amount paid for regular hours: ":<15}{"$"}{total_RegPay:<20.2f}')
        print(f'{"Total amount paid in gross: ":<15}{"$"}{total_GrossPay:<20.2f}\n')





