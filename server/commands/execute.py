
def execute(args, server):
    current_client = server.get_current_client()

    if current_client is None:
        print("\nNo client selected.\n")
        return
