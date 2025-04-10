import utils


def select_client(args, server):
    if not args:
        return print("\nNo ID provided\n")

    try:
        client_id = int(args[0])
    except ValueError:
        return print(f"\nInvalid ID: {args[0]}\n")

    client = server.get_client_by_id(client_id)
    if client is None:
        return print(f"\nClient with ID {client_id} not found\n")

    server.set_current_client(client)

    utils.show_logo()
    print(f"\nClient {client_id} selected\n")
