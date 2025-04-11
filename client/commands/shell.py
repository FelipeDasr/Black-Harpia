import subprocess
import socket


def shell(args, server: socket.socket):
    response = '\n\033[1;92msuccess\033[0;0m, command executed.\n'
    command = " ".join(args)

    try:
        execution = subprocess.Popen(command, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        out, err = execution.communicate()

        if out: response = out.decode('utf-8', 'ignore')
        elif err: response = err.decode('utf-8', 'ignore')

    except subprocess.CalledProcessError as e:
        response = f"Error executing command: {e.stderr}"

    try:
        server.send(response.encode('utf-8'))
    except socket.error as e:
        pass