def hello(name):
    print("hello " + name)

def add(a: int, b: int):
    return a + b

# This is from Casey!
def subtract(a: int, b: int):
    return a - b

def reverse_string(s: str):
    return s[::-1]

def connect_to_db(s: str):
    # Placeholder for database connection logic
    print(f"Connecting to database with connection string: {s}")

def main():
    #print("hello world")
    hello("Microsoft")
    print(add(3, 4))
    print(subtract(7, 2))
    print(reverse_string("hello"))
    connect_to_db("Server=myServerAddress;Database=myDataBase;User Id=myUsername;Password=myPassword;")


if __name__ == "__main__":
    main()
