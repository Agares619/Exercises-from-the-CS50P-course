name = input("what's is your name? ")

with open("name.txt", "a") as file:
    file.write(f"{name}\n")

