def generate_greeting(name, color):
    """Generate a personalized greeting message."""
    return f"Hello, {name}! It's great to meet you. I hear your favorite color is {color} - excellent choice!"


def main():
    name = input("What is your name? ")
    color = input("What is your favorite color? ")
    greeting = generate_greeting(name, color)
    print(greeting)


if __name__ == "__main__":
    main()
