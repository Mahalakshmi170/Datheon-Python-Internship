import datetime
import random
import ast
import operator

# NOVA - Smart Terminal Chatbot

print("=" * 50)
print("       NOVA - SMART TERMINAL ASSISTANT")
print("=" * 50)

print("\nNOVA: Hello! I am NOVA, your smart assistant.")
name = input("NOVA: What is your name? ")

print(f"\nNOVA: Nice to meet you, {name}!")
print("NOVA: Type 'help' to see what I can do.")

notes = []

jokes = [
    "Why do programmers prefer dark mode? Because light attracts bugs!",
    "Why did the computer go to the doctor? It had a virus!",
    "Why was the Python developer calm? Because they knew how to handle exceptions!"
]

quotes = [
    "Believe in yourself. You are stronger than you think!",
    "Small steps every day lead to big achievements.",
    "Success starts with the decision to try.",
    "Never stop learning. Your future is created by what you learn today."
]


def calculate(expression):
    allowed_operators = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Pow: operator.pow,
        ast.Mod: operator.mod,
        ast.USub: operator.neg
    }

    def evaluate(node):
        if isinstance(node, ast.Expression):
            return evaluate(node.body)

        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value

        if isinstance(node, ast.BinOp):
            op = allowed_operators.get(type(node.op))
            if op is None:
                raise ValueError("Invalid operator")
            return op(evaluate(node.left), evaluate(node.right))

        if isinstance(node, ast.UnaryOp):
            op = allowed_operators.get(type(node.op))
            if op is None:
                raise ValueError("Invalid operator")
            return op(evaluate(node.operand))

        raise ValueError("Invalid calculation")

    tree = ast.parse(expression, mode="eval")
    return evaluate(tree)


def show_help():
    print("\n========== NOVA COMMANDS ==========")
    print("hello       - Greet NOVA")
    print("time        - Show current time")
    print("date        - Show today's date")
    print("calculate   - Calculate a math expression")
    print("note        - Save a personal note")
    print("show notes  - View saved notes")
    print("motivate    - Get a motivational quote")
    print("joke        - Hear a programming joke")
    print("about       - About NOVA")
    print("help        - Show all commands")
    print("bye         - Exit chatbot")
    print("===================================")


while True:

    user_input = input(f"\n{name}: ").strip()
    message = user_input.lower()

    if message in ["bye", "exit", "quit"]:
        print(f"\nNOVA: Goodbye, {name}! Keep learning and keep growing!")
        print("NOVA: Have a wonderful day!")
        break

    elif message in ["hello", "hi", "hey"]:
        print(f"NOVA: Hello {name}! How can I help you today?")

    elif message == "time":
        current_time = datetime.datetime.now().strftime("%I:%M:%S %p")
        print("NOVA: Current time is", current_time)

    elif message == "date":
        current_date = datetime.datetime.now().strftime("%d-%m-%Y")
        print("NOVA: Today's date is", current_date)

    elif message.startswith("calculate "):
        expression = user_input[10:].strip()

        try:
            result = calculate(expression)
            print("NOVA: Answer =", result)
        except Exception:
            print("NOVA: Invalid calculation. Please try again.")

    elif message == "note":
        note = input("NOVA: Enter your note: ").strip()

        if note:
            notes.append(note)
            print("NOVA: Your note has been saved!")
        else:
            print("NOVA: Empty note cannot be saved.")

    elif message == "show notes":
        if notes:
            print("\nNOVA: Your saved notes:")
            for index, note in enumerate(notes, start=1):
                print(f"{index}. {note}")
        else:
            print("NOVA: You haven't saved any notes yet.")

    elif message == "motivate":
        print("\nNOVA:", random.choice(quotes))

    elif message == "joke":
        print("\nNOVA:", random.choice(jokes))

    elif message == "about":
        print("\nNOVA is a smart rule-based terminal chatbot.")
        print("It can calculate, save notes and assist with daily tasks.")

    elif message == "help":
        show_help()

    else:
        print("NOVA: I'm still learning!")
        print("NOVA: Type 'help' to see the commands I understand.")