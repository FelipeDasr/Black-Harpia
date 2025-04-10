import sys

import utils


def quit_(_, server):
    current_client = server.get_current_client()

    if current_client is not None:
        server.set_current_client(None)
        utils.show_logo()

        print(f"\nClient {current_client.id} deselected\n")
        return

    utils.clear_screen()
    print("\nSee you next time!\n")

    server.close()
    sys.exit(1)