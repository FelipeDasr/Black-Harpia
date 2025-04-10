from platform import system
import os


def clear_screen():
    if system() == 'Windows':
        os.system('cls')
    else:
        os.system('clear')

def show_logo():
    clear_screen()
    print("""\n
███   █    ██   ▄█▄    █  █▀     █   █ ██   █▄▄▄▄ █ ▄▄  ▄█ ██   
█  █  █    █ █  █▀ ▀▄  █▄█       █   █ █ █  █  ▄▀ █   █ ██ █ █  
█ ▀ ▄ █    █▄▄█ █   ▀  █▀▄       ██▀▀█ █▄▄█ █▀▀▌  █▀▀▀  ██ █▄▄█ 
█  ▄▀ ███▄ █  █ █▄  ▄▀ █  █      █   █ █  █ █  █  █     ▐█ █  █ 
███       ▀   █ ▀███▀    █           █     █   █          ▐    █ 
             █          ▀           ▀     █   ▀               █   v1.0
            ▀                           ▀                   ▀

By FelipeDasr
""")