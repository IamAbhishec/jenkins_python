command = input("enter the command: ")

match command:
    case "start":
        print("Starting the system...")
    case "stop":
        print("Stopping the system...")
    case "restart":
        print("Restarting the system...")
    case _:
        print("Unknown command")

print(command)
