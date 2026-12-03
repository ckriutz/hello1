def hello(name):
    print("hello " + name)


def main():
    #print("hello world")
    hello("Microsoft")
    print(add(3, 4))
    print(subtract(7, 2))

def add(a: int, b: int):
    return a + b

# This is from Casey!
def subtract(a: int, b: int):
    return a - b


if __name__ == "__main__":
    main()
