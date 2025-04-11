import utils


def help_(_, __):
    utils.show_logo(True)
    print("""
Name:
  BlackHarpia - A powerful tool for pentesters and red teamers

Author:
  FelipeDasr - https://github.com/FelipeDasr

Repository:
    Black-Harpia - https://github.com/FelipeDasr/Black-Harpia

Examples:
    clients             # List all connected clients
    select-client 32    # Select client with ID 32
    help                # Show this help message
    
Commands:
    clients             # List all connected clients
                        # All clients info is shown (ID, IP, Connection Port, Connection Date)
                     
    select-client <ID>  # Select client with ID <ID>
                        # After selecting a client, all commands will be sent to that client
                       
    exit                # Exit the program or disconnect from the current client
    quit                # Exit the program or disconnect from the current client
    clear               # Clear the screen
    cls                 # Clear the screen
    
    help                # Show this help message
    """)