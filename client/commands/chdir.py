import os
import socket


def chdir(args, server: socket.socket):
    path = '\t'.join(args)
    response = " "

    if path:
        path = path.replace('/', '\\')
        if os.path.isdir(path):
            os.chdir(path)
        else:
            response = "\n\033[1;31merror\033[0;0m. the path doesn't exists!\n"
    else:
        response = f'\n{os.getcwd()}\n'

    try:
        server.send(response.encode('utf-8'))
    except socket.error as e:
        print(f"Socket error: {e}")