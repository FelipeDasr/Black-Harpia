from commands import CommandsController

from server import Server

server = Server()
controller = CommandsController()

try:
    controller.initialize(server)
    server.accept_connections_async()

    while True:
        command = input("> ")
        controller.execute_command(command)

except KeyboardInterrupt:
    print("Keyboard interrupt received, shutting down the server.")

except Exception as e:
    print("An error occurred:", e)

finally:
    server.close()
    print("Server closed.")