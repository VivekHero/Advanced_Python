def outer(inner):
    def wrapper(n):
        return inner(n.upper())
    return wrapper

@outer
def display_greeting(name):
    print(f"Welcome {name}")

display_greeting("Sam")