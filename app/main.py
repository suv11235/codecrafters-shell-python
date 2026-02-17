import sys


def main():
    sys.stdout.write("$ ")
    # Captures the user's command in the "command" variable
    command = input()
    if command == "exit":
        sys.exit()
    ## Prints the "<command>: command not found" message
    print(f"{command}: command not found")
    return main()


if __name__ == "__main__":
    main()
