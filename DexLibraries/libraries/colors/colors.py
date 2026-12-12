# Dex colors library, v1.0.0
# API: red, green, yellow, blue, magenta, cyan, white
_RESET = "\033[0m"
_CODES = {
    "red": "\033[31m",
    "green": "\033[32m",
    "yellow": "\033[33m",
    "blue": "\033[34m",
    "magenta": "\033[35m",
    "cyan": "\033[36m",
    "white": "\033[37m",
}

def _print_color(color, value):
    print(_CODES[color] + str(value) + _RESET)

def red(value): _print_color("red", value)
def green(value): _print_color("green", value)
def yellow(value): _print_color("yellow", value)
def blue(value): _print_color("blue", value)
def magenta(value): _print_color("magenta", value)
def cyan(value): _print_color("cyan", value)
def white(value): _print_color("white", value)
def print_red(value): red(value)
def print_green(value): green(value)
