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
    if command[:5] == "type ":
        if command[5:] in ["echo", "exit", "type"]:
            # Prints the type of the command after "type "
            print(f"{command[5:]} is a shell builtin")
        else:
            print(f"{command[5:]}: command not found")
        return main()
    ## Prints the "<command>: command not found" message
    print(f"{command}: command not found")
    return main()


if __name__ == "__main__":
    main()
