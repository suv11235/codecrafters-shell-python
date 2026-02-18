import os
import subprocess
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
        cmd = command[5:]
        if cmd in ["echo", "exit", "type"]:
            # Prints the type of the command after "type "
            print(f"{cmd} is a shell builtin")
        else:
            path_env = os.environ.get("PATH", "")
            for directory in path_env.split(":"):
                full_path = os.path.join(directory, cmd)
                if os.path.isfile(full_path) and os.access(full_path, os.X_OK): #Checking if the file exists and is executable
                    print(f"{cmd} is {full_path}")
                    break
            else:
                print(f"{cmd}: not found")
        return main()
    parts = command.split()
    if parts:
        cmd = parts[0]
        args = parts[1:]
        if cmd in ["echo", "exit", "type"]:
            return main()
        path_env = os.environ.get("PATH", "")
        for directory in path_env.split(":"):
            full_path = os.path.join(directory, cmd)
            if os.path.isfile(full_path) and os.access(full_path, os.X_OK): #Checking if the file exists and is executable
                subprocess.run([cmd, *args], executable=full_path)
                return main()
        print(f"{cmd}: command not found")
        return main()
    ## Prints the "<command>: command not found" message
    print(f"{command}: command not found")
    return main()


if __name__ == "__main__":
    main()
