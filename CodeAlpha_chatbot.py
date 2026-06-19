import CodeAlpha_HangmanGame
import datetime
now = datetime.datetime.now()

def chatbot(message, user_name):
    message = message.lower().strip()

    if message in ["hello", "hi", "hey"]:
        return f"Hello {user_name}! I'm your simple rule based chatbot. How can I help you today?"
    elif message == "how are you":
        return f"I'm fine {user_name}!, thanks for asking. I'm here and ready to help you"
    elif message in ["what is your name", "who are you"]:
        return "I'm a simple chatbot created in Python. I reply using predefined rules."
    elif message in ["game","play hangman"]:
        CodeAlpha_HangmanGame.hangman_game()
        return  "i hope you enjoyed Hangman!"
    elif message == "bye":
        return f"Goodbye {user_name}! It was nice talking with you."
    elif message == "time":
        return "Current time is: " + now.strftime("%I:%M %p")
    elif message == "date":
        return "Today's date is: " + now.strftime("%d-%b-%Y")
    elif message == "day":
        return "Today is: " + now.strftime("%A")
    elif message == "help":
        return "Available commands: hello, time, date, day, help, calc, game and bye."

    elif message == "calc":
        num1 = int(input("Enter a number: "))
        operator = input("Enter operator (+,-,*,/,%,^,>,<,<=,>=,==,!=): ")
        num2 = int(input("Enter another number: "))
        if operator == "+":
            return "Result :" + str(num1 + num2)
        elif operator == "-":
            return "Result :" + str(num1 - num2)
        elif operator == "*":
            return "Result : " + str(num1 * num2)
        elif operator == "/":
            if num2 == 0:
                return "Result : Zero division error"
            else:
                return "Result : " + str(num1 / num2)
        elif operator == "%":
            return "Result : " + str(num1 % num2)
        elif operator == "^":
            return "Result : " + str(num1 ** num2)
        elif operator == ">":
            return "Result : " + str(num1 > num2)
        elif operator == "<":
            return "Result : " + str(num1 < num2)
        elif operator == "<=":
            return "Result : " + str(num1 <= num2)
        elif operator == ">=":
            return "Result : " + str(num1 >= num2)
        elif operator == "==":
            return "Result : " + str(num1 == num2)
        elif operator == "!=":
            return "Result : " + str(num1 != num2)
        else:
            return "Invalid operator. Try again."

    else:
        return "I'm not sure I understand that yet, but I'm still learning simple responses."

name = input("What is your name?\n")
print(f"Chatbot: Hi {name}!, I am your chatbot. Type 'bye' to exit.")

while True:
    user_input = input(f"{name}: ")
    reply = chatbot(user_input, name)
    print("Chatbot:", reply)

    if user_input.lower().strip() == "bye":
        break