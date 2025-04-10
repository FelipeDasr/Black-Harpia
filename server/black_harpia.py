from commands import CommandsController

from server import Server
from utils import show_logo, get_terminal_display

server = Server()
controller = CommandsController()

try:
    show_logo(True)

    controller.initialize(server)
    server.accept_connections_async()

    while True:
        terminal_display = get_terminal_display(server.get_current_client())
        command = input(terminal_display)

        controller.execute_command(command)

except KeyboardInterrupt:
    print("Keyboard interrupt received, shutting down the server.")

except Exception as e:
    print("An error occurred:", e)

finally:
    server.close()
    print("Server closed.")