import threading
import socket

from client import Client


class Server:
    def __init__(self, host='localhost', port=7777):
        self.host = host
        self.port = port

        # Threads control
        self.is_accepting_connections = False
        self.accept_clients_thread = threading.Thread(target=self.accept_connections_sync)

        # Socket definition
        self.server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server.bind((self.host, self.port))

        # Clients control
        self.next_user_id = 0
        self.clients = []
        self.current_client = None

    def accept_connections_async(self):
        self.accept_clients_thread.start()

    def accept_connections_sync(self):
        try:
            self.is_accepting_connections = True
            self.server.listen()

            while self.is_accepting_connections:
                try:
                    # Set a timeout for the accept() call
                    self.server.settimeout(1.0)
                    connection, address = self.server.accept()

                    threading.Thread(
                        target=self.add_new_client,
                        args=(self.get_next_user_id(), connection, address)
                    ).start()

                except socket.timeout:
                    pass

                except Exception as e:
                    print("Stop accepting connections.")
                    self.is_accepting_connections = False
                    break

        except OSError as osError:
            print(osError)
            return self.close()

    def get_next_user_id(self):
        self.next_user_id += 1
        return self.next_user_id

    def add_new_client(self, id_, connection, address):
        new_client = Client(id_, connection, address)
        self.clients.append(new_client)
        return

    def get_client_by_id(self, id_) -> Client:
        for client in self.clients:
            if client.id == id_:
                return client

        return None

    def get_current_client(self) -> Client:
        return self.current_client

    def set_current_client(self, client: Client):
        self.current_client = client

    def disconnect_client_by_id(self, id_) -> bool:
        client = self.get_client_by_id(id_)
        if client:
            client.close()
            self.clients.remove(client)
            return True

        return False

    def close(self):
        self.is_accepting_connections = False
        self.clients = []
        self.server.close()

        # Wait for the accept_clients_thread to finish if it's still running
        if self.accept_clients_thread.is_alive():
            self.accept_clients_thread.join()
