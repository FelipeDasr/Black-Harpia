from .select_client import select_client
from .list_clients import list_clients
from .execute import execute
from .clear import clear
from .quit import quit_
from .help import help_


class CommandsController:
    def __init__(self):
        self.server = None
        self.commands = {}

    def initialize(self, server):
        self.server = server
        self.register_all_commands()

    def execute_command(self, line):
        sliced_line = line.split(" ")
        command_name = sliced_line[0]

        if command_name in self.commands:
            return self.commands[command_name](sliced_line[1:], self.server)
        else:
            # Default execution
            return self.commands["__send_shell_command__"](sliced_line, self.server)

    def register_command(self, command_name, command_function):
        self.commands[command_name] = command_function

    def register_all_commands(self):
        self.register_command("select-client", select_client)
        self.register_command("clients", list_clients)
        self.register_command("exit", quit_)
        self.register_command("quit", quit_)

        self.register_command("clear", clear)
        self.register_command("cls", clear)

        self.register_command("help", help_)

        self.register_command("__send_shell_command__", execute)