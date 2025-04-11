from colors import cyan, yellow, reset_color, bold
from platform import system

import os


def clear_screen():
    if system() == 'Windows':
        os.system('cls')
    else:
        os.system('clear')

def show_logo(all_infos=False):
    clear_screen()
    display = f"""\n{cyan}
███   █    ██   ▄█▄    █  █▀     █   █ ██   █▄▄▄▄ █ ▄▄  ▄█ ██   
█  █  █    █ █  █▀ ▀▄  █▄█       █   █ █ █  █  ▄▀ █   █ ██ █ █  
█ ▀ ▄ █    █▄▄█ █   ▀  █▀▄       ██▀▀█ █▄▄█ █▀▀▌  █▀▀▀  ██ █▄▄█ 
█  ▄▀ ███▄ █  █ █▄  ▄▀ █  █      █   █ █  █ █  █  █     ▐█ █  █ 
███       ▀   █ ▀███▀    █           █     █   █          ▐    █ 
             █          ▀           ▀     █   ▀               █   v1.0
            ▀                            ▀                   ▀{reset_color}
"""

    if all_infos:
        display += f"\nBy {yellow}FelipeDasr{reset_color}\n"

    print(display)

def get_terminal_display(current_client=None):
    arrow = "▶ "

    if current_client is not None:
        user_address = current_client.address
        return f"{current_client.id} ▶ {user_address[0]} ({user_address[1]}) ▶ "

    return arrow