def greet(name):
    return f"Hello {name}, welcome to GitHub!"

if __name__ == "__main__":
    user_name = input("Enter your name: ")
    print(greet(user_name))