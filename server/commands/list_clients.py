from colors import light_green, reset_color


def list_clients(_, server):
    clients = server.get_clients()
    if len(clients) == 0:
        print("\nNo connected clients.\n")
        return

    print("\n◉ ID\tIP\t\tPort\t\tConnected at\n" + "─" * 59)
    for client in clients:
        print(f"{light_green}◉{reset_color} {client.id}\t{client.address[0]}\t{client.address[1]}\t\t{client.connected_at}")

    print(("─" * 59) + f"\n\nTotal: {len(clients)} client(s) connected.\n")
