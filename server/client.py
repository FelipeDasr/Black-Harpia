from datetime import datetime


class Client:
    def __init__(self, id_, connection, address):
        self.id = id_
        self.connected_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        self.connection = connection
        self.address = address

    def close(self):
        self.connection.close()
        return True