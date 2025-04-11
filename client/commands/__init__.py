from .chdir import chdir
from .shell import shell


class CommandsController:
    def __init__(self, server_connection):
        self.server = server_connection
        self.commands = {}

    def register_command(self, command_name, command_function):
        self.commands[command_name] = command_function

    def execute_command(self, line):
        sliced_line = line.split(" ")
        command_name = sliced_line[0]

        if command_name in self.commands:
            return self.commands[command_name](sliced_line[1:], self.server)
        else:
            # Default execution (shell commands)
            return self.commands["__execute_shell_command__"](sliced_line, self.server)

    def register_all_commands(self):
        self.register_command("chdir", chdir)
        self.register_command("cd", chdir)

        self.register_command("__execute_shell_command__", shell)