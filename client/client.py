# -*- coding: utf-8 -*-

import socket
import time

while True:
    try:
        client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client.connect(('localhost', 7777))
        time.sleep(60000)

    except Exception as e:
        print('\nNão foi possível se conectar ao servidor!\n\n', e)
        time.sleep(5)
