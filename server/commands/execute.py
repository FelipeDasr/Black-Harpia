
def execute(args, server):
    if server.send_text_command_to_current_client(' '.join(args)):
        response = server.receive_text_from_current_client()
        if response:
            print('\n' + response + '\n')
