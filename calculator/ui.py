"""Terminal display helpers."""


LEN_LINE = 50
COLORS = {
    'reset': '\033[m',
    'red': '\033[31m',
    'green': '\033[32m',
    'yellow': '\033[33m',
    'cyan': '\033[36m'
}

def line():
    """Print a horizontal separator line."""
    print('-' * LEN_LINE)


def title(txt):
    """Print a cyan text centered between two separator lines.

    Args:
        txt: The title text to display.
    """
    line()
    print(colorize(txt.center(LEN_LINE), 'cyan'))
    line()


def format_number(num):
    """Format a number for display in the terminal.

    Shows at most 6 decimal places and at most 15 significant digits,
    which is all the precision a float can hold, so large numbers do
    not show wrong digits at the end. Trailing zeros are removed, whole
    numbers are shown without a decimal point, and tiny values that
    round to zero are shown as 0 (never -0).

    Args:
        num: The number to format.

    Returns:
        The formatted number as a string.
    """

    decimals = 15 - len(str(int(abs(num))))
    if decimals > 6:
        decimals = 6
    elif decimals < 0:
        decimals = 0
    num = round(num, 6)
    if num.is_integer():
        return str(int(num))
    else:
        txt_num = f'{num:.{decimals}f}'
        return txt_num.rstrip('0').rstrip('.')

def format_result(num):
    """Format a calculation result for display in the terminal.

    Results that are very large or very small are shown in scientific
    notation (for example, 1e+20 or 1e-07). All other results use the
    regular formatting from format_number.

    Args:
        num: The result to format.

    Returns:
        The formatted result as a string.
    """
    if abs(num) >= 1e15 or (abs(num) < 1e-6 and abs(num) != 0):
        return f"{num:g}"
    return format_number(num)


def format_expression(num1, symbol, num2, result):
    """Build the text of a calculation, such as '2 + 3 = 5'.

    The operands are shown exactly as the user typed them. The result
    is formatted with format_result, so very large or very small
    values use scientific notation.

    Args:
        num1: First operand, as typed by the user.
        symbol: Operation symbol (e.g. '+', '**').
        num2: Second operand, as typed by the user.
        result: Result of the operation, as a float.

    Returns:
        The text of the calculation.
    """
    return f'{num1} {symbol} {num2} = {format_result(result)}'


def colorize(text, color):
    """Wrap a text in an ANSI color code.

    Args:
        text: The text to be colored.
        color: Name of the color: 'red', 'green', 'yellow' or 'cyan'.

    Returns:
        The text wrapped with the color code and the reset code.
    """
    return f'{COLORS[color]}{text}{COLORS["reset"]}'
