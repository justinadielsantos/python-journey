# command = ""
# while command.lower() != "quit":
#     command = input(">")
#     print("ECHO", command)

# No need to deine the command variable
while True:
    command = input(">")
    print("ECHO", command)
    if command.lower() == "quit":
        break
