import time
import os
import random

HEADER = "WELCOME TO THE REALM OF ViCTuS!"

time.sleep(1)
print("ViCTuS AI")
time.sleep(2)

# Login loop
while True:
    print("Welcome! Let's set up your ViCTuS account.")

    time.sleep(2)

    username = input("ENTER YOUR USERNAME : ")
    password = input("SET YOUR PASSWORD : ")
    password2 = input("ENTER THE PASSWORD AGAIN : ")

    if password2 != password:
        print("ENTER THE SAME PASSWORD")
        time.sleep(2)
        os.system("cls")
        continue
    else:
        print("REGISTERING YOUR ACC...")
        time.sleep(2)
        print("YOU HAVE BEEN SUCCESSFULLY SIGNED IN!")
        time.sleep(2)
        os.system("cls")
        break  

# Main system
while True:
    print(HEADER)
    time.sleep(1)
    print("HOME : 1.Commands     2.Logout")
    time.sleep(1)

    command_checker = input("CHOOSE ONE TO CONTINUE; Commands, Logout : ").lower()

    if "commands" in command_checker:
        print("COMMANDS AVAILABLE : info, status, time, calculator, fun, clear, exit")

        # Command loop 
        while True:
            commands = input("ENTER A COMMAND : ").lower()

            if "status" in commands:
                print("LOADING THE CURRENT STATUS...")
                time.sleep(2)
                print("USERS = 163 | UPTIME = ONLINE | PING = 15.43")
                time.sleep(1)
                print("  ")

            elif "time" in commands:
                print("CURRENT TIME :", time.strftime("%H:%M:%S"))
                time.sleep(1)
                print(" ")
                

            elif "calculator" in commands:
                n1 = float(input("ENTER NUMBER 1 : "))
                n2 = float(input("ENTER NUMBER 2 : "))
                task = input("TASK (add, subtract, multiply, divide) : ").lower()

                if "add" in task:
                    print("RESULT =", n1 + n2)
                    time.sleep(1)
                    print(" ")
                elif "subtract" in task:
                    print("RESULT =", n1 - n2)
                    time.sleep(1)
                    print(" ")
                elif "multiply" in task:
                    print("RESULT =", n1 * n2)
                    time.sleep(1)
                    print(" ")
                elif "divide" in task:
                    print("RESULT =", n1 / n2)
                    time.sleep(1)
                    print(" ")
                else:
                    print("PLEASE ENTER A VALID OPERATION")
                    time.sleep(1)
                    print(" ")

            elif "fun" in commands:
                print("COMMANDS AVAILABLE : jokes, uglymeter (coming soon)")
                fun_cmd = input("Enter a FUN COMMAND : ").lower()

                if fun_cmd == "jokes":
                    jokes = [
                        "Why did the bicycle fall over? Because it was two tired.",
                        "Why don’t eggs tell jokes? They’d crack each other up.",
                        "What do you call fake spaghetti? An impasta.",
                        "Why did the math book look sad? Because it had too many problems.",
                        "Why did the computer go to sleep? Because it was tired."
                    ]
                    print(random.choice(jokes))
                    time.sleep(1)
                    print(" ")
                else:
                    print("INVALID COMMAND")
                    time.sleep(1)
                    print(" ")

            elif "info" in commands:
                print(
                    "Hey, I am ViCTuS! "
                    "Your Smart CLI Assistant developed by a student. "
                    "Thank you for using me!"
                )
                time.sleep(1)
                print(" ")

            elif "clear" in commands:
                print("Clearing The Screen...")
                time.sleep(3)
                os.system("cls")
                print(HEADER)

            elif "exit" in commands:
                print("EXITING...")
                time.sleep(3)
                os.system("cls")
                break 

            else:
                print("UNKNOWN COMMAND")

    elif "logout" in command_checker:
        password_checker = input("ENTER YOUR ACC PASSWORD : ")

        if password_checker == password:
            print("LOGGING OUT...")
            time.sleep(2)
            os.system("cls")
            break   
        else:
            print("PLEASE ENTER THE CORRECT PASSWORD")
            time.sleep(2)
            os.system("cls")

    else:
        print("PLEASE ENTER A VALID OPERATION")
        time.sleep(2)
        os.system("cls")