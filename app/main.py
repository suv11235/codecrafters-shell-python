import sys


def main():
    sys.stdout.write("$ ")
    # Captures the user's command in the "command" variable
    command = input()
    if command == "exit":
        sys.exit()
    if command[:5] == "echo ":
        # Prints the text after "echo "
        print(command[5:])
        return main()
    ## Prints the "<command>: command not found" message
    print(f"{command}: command not found")
    return main()


if __name__ == "__main__":
    main()
