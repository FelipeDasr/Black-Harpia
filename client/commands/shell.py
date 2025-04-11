import subprocess
import socket


def shell(args, server: socket.socket):
    response = '\033[1;92msuccess\033[0;0m, command executed.'
    command = " ".join(args)

    try:
        execution = subprocess.Popen(command, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        out, err = execution.communicate()

        if out: response = out.decode('utf-8', 'ignore')
        elif err: response = err.decode('utf-8', 'ignore')

    except subprocess.CalledProcessError as e:
        response = f"Error executing command: {e.stderr}"

    try:
        server.send(f'\n{response}\n'.encode('utf-8'))
    except socket.error as e:
        pass