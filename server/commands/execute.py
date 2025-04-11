
def execute(args, server):
    command_was_sent = server.send_text_command_to_current_client(' '.join(args))

    if command_was_sent:
        response = server.receive_text_from_current_client()
        if response: print(response)
