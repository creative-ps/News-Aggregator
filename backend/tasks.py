import random

def EnterNameAndAgeAfter10Years(name,age):
    name = str(input("Enter your name: "))
    age = int(input("Enter your age: "))
    print("Your name is: " + name)
    print("Your age is: " + str(age + 10))


# EnterNameAndAgeAfter10Years("John", 25)

def celcius_to_fahrenheit_and_back(temp):
    try: 
        temp = int(input("Enter temperature: "))
        fahrenheit = (round(temp * 9/5) + 32)
        print(f"{temp}°C is equal to {fahrenheit}°F")
        celcius = round((fahrenheit - 32) * 5/9)
        print(f"{fahrenheit}°F is equal to {celcius}°C")
    except ValueError:
        print("Invalid input. Please enter a valid number.")

# celcius_to_fahrenheit_and_back(12)

def num_check_even_odd():
    while True:
        num = input("Enter any number (or 'quit' to exit): ")
        if num == "quit":
            return False
        try:
            number = int(num)
        except ValueError:
            print("Wrong input.")
            continue

        if number % 2 == 0:
            print(f"You entered an Even number {number}.")
        else:
            print(f"You entered an Odd number {number}.")
        
# num_check_even_odd()

def choose_secret_number():
    while True:
        secret_number = random.randint(1, 20)
        num = int(input("Enter a number between 1 and 20: "))
        if num < 5:
            print("Too Low!")
            continue
        elif num > 15:
            print("Too High!")
            continue
        elif num > 4 and num < 16 and num == secret_number:
            print(f"You found a secret num {secret_number}.")
            break
        else:
            print(f"Wrong guess! The secret number was {secret_number}. Try again.")
# choose_secret_number()

def count_words_occurence_inside_a_sentence(any_sentence):
    if any_sentence == "" and any_sentence == None and any_sentence != isinstance(any_sentence, str):
        print("Invalid input. Please enter a valid sentence.")
        return
    feed_table = dict()
    words = iter(any_sentence.split())
    for word in words:
        lower_word = word.lower().strip(".")
        if lower_word in feed_table:
            feed_table[lower_word] += 1
        else:
            feed_table[lower_word] = 1
    print(feed_table)
        # print(f"{word} occurs {any_sentence.count(word)} times in the sentence.")

# count_words_occurence_inside_a_sentence("This is a test sentence. This sentence is for testing purposes. Testing is important.")

def add_subtract_multiply_divide():
    while True:
        text = input("calculate: ").strip().lower()
        for char in ("+", "-", "*", "/"):
            if char in text:
                text_list = text.split(char)
                first = int(text_list[0].strip())
                second = int(text_list[1].strip())
                if char == "+":
                    result = first + second
                elif char == "-":
                    result = first - second
                elif char == "*":
                    result = first * second
                elif char == "/":
                    result = first / second if second != 0 else "Error: Division by zero"
                print(f"Result: {result}")
        
# add_subtract_multiply_divide()


def add_view_delete_tasks():
    tasks = []
    while True:
        task = input("Enter a task (or 'view' to see tasks, 'delete' to remove a task, 'quit' to exit): ").strip().lower()
        if task == "view" and tasks:
             for item in range(len(tasks)):
                 print(tasks[item])
        elif task == "delete" and tasks:
            tasks.pop(0)
            print("First task has been deleted.")
        elif task == 'quit':
            break
        else:
            tasks.append(task)

# add_view_delete_tasks()
import json
def add_view_delete_save_tasks():
    tasks = []
    with open("tasks.json","r", encoding="utf-8") as file:
        contents = file.read()
        data = json.loads(contents) if contents else []
        while True:
            task = input("Enter a task (or 'view' to see tasks, 'delete' to remove a task, 'quit' to exit): ").strip().lower()
            if task == "view":
                print(data)
            elif task == "delete":
                data.pop(0)
                print("First task has been deleted.")
            elif task == 'quit':
                break
            else:
                tasks.append(task)
                with open("tasks.json","a",encoding="utf-8") as file:
                    json.dump(tasks, file, indent="4")

# add_view_delete_save_tasks()  

with open("./tasks.json","r", encoding="utf-8") as file:
    contents = file.read()
    print(contents)



