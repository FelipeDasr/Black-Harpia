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

    def send_text_command_to_current_client(self, command):
        if self.current_client is None:
            print("\nNo client selected.\n")
            return

        try:
            command = command.encode('utf-8')
            self.current_client.connection.send(command)
        except socket.error as e:
            self.disconnect_client_by_id(self.current_client.id, True)
            return False

        return True

    def receive_text_from_current_client(self):
        if self.current_client is None:
            print("\nNo client selected.\n")
            return

        try:
            response = self.current_client.connection.recv(1000000)
            if not response:
                self.disconnect_client_by_id(self.current_client.id, True)
                return

            return response.decode('utf-8')
        except socket.error as e:
            self.disconnect_client_by_id(self.current_client.id, True)
            return



    def get_client_by_id(self, id_) -> Client:
        for client in self.clients:
            if client.id == id_:
                return client

        return

    def get_current_client(self) -> Client:
        return self.current_client

    def set_current_client(self, client: Client):
        self.current_client = client

    def get_clients(self):
        return self.clients

    def disconnect_client_by_id(self, id_, show_info_message = False) -> bool:
        client = self.get_client_by_id(id_)
        if client:
            client.close()
            self.clients.remove(client)

            if self.current_client and self.current_client.id == id_:
                self.set_current_client(None)

            if show_info_message:
                print(f"\nClient {client.id} disconnected.\n")

            return True

        return False

    def close(self):
        self.is_accepting_connections = False
        self.clients = []
        self.server.close()

        # Wait for the accept_clients_thread to finish if it's still running
        if self.accept_clients_thread.is_alive():
            self.accept_clients_thread.join()
