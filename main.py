def hello(name):
    print("hello " + name)

def add(a: int, b: int):
    return a + b

# This is from Casey!
def subtract(a: int, b: int):
    return a - b

def reverse_string(s: str):
    return s[::-1]

def main():
    #print("hello world")
    hello("Late Nights!")
    print(add(3, 4))
    print(subtract(7, 2))
    print(reverse_string("hello"))


if __name__ == "__main__":
    main()
