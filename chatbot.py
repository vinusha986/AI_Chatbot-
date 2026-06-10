import datetime


name = input("Enter is your name? ")
print("chatbot: Hello " ,name)
while True:
    user = input("You: ").lower()
    if user == "hi":
        print("chatbot: Hello " ,name)
    elif user == "how are you?":
        print("chatbot: I am fine, thank you for asking.")
    elif user == "what is your name?":
        print("chatbot: My name is Chatbot.")
    elif user =="time":
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        print("chatbot: The current time is " ,current_time)
    elif user == "date":
        current_date = datetime.datetime.now().strftime("%Y-%m-%d")
        print("chatbot: Today's date is " ,current_date)
    elif user == "add":
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        result = num1 + num2
        print("chatbot: The result of addition is " ,result)
    elif user == "subtract":
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        result = num1 - num2
        print("chatbot: The result of subtraction is " ,result)
    elif user == "multiply":
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        result = num1 * num2
        print("chatbot: The result of multiplication is " ,result)
    elif user == "divide":
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        if num2 != 0:
            result = num1 / num2
            print("chatbot: The result of division is " ,result)
        else:
            print("chatbot: Cannot divide by zero.")
    elif user == "bye":
        print("chatbot: Goodbye " ,name)
        break
    else:
        print("chatbot: I am sorry, I don't understand that.") 
