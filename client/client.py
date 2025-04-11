# -*- coding: utf-8 -*-

import socket
import time

from commands import CommandsController

while True:
    try:
        server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        controller = CommandsController(server)

        server.connect(('localhost', 7777))
        controller.register_all_commands()

        while True:
            command = server.recv(1000000).decode('utf-8')
            controller.execute_command(command)

        time.sleep(60000)

    except Exception as e:
        print('\nNão foi possível se conectar ao servidor!\n\n', e)
        time.sleep(5)
