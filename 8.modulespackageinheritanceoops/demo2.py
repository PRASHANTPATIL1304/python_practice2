#run program from current module then we use name variable 


def addition(a, b):
    return a + b


if __name__ == "__main__":
    print("This file is executed directly")

    result = addition(10, 30)

    print("Addition:", result)
