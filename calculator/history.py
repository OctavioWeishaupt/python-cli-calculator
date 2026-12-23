"""Calculation history stored in a text file."""

HISTORY_FILE = 'history.txt'


def save_entry(num1, symbol, num2, result):
    """Append one calculation to the history file.

    The operands are saved exactly as the user typed them and the
    result as a number, separated by ';', one calculation per line.
    The file is created if it does not exist.

    Args:
        num1: First operand, as typed by the user.
        symbol: Operation symbol (e.g. '+', '**').
        num2: Second operand, as typed by the user.
        result: Result of the operation, as a float.
    """
    line = f'{num1};{symbol};{num2};{result}\n'
    with open(HISTORY_FILE, 'a', encoding='utf-8') as file:
        file.write(line)


def get_entries():
    """Read the history file and return its entries.

    Lines that cannot be parsed (blank, incomplete or with invalid
    values) are skipped.

    Returns:
        A list of dicts with the keys 'num1', 'symbol', 'num2' and
        'result', in the order they were saved. The list is empty if
        the file does not exist yet.
    """
    entries = []
    try:
        with open(HISTORY_FILE, 'r', encoding='utf-8') as file:
            lines = file.readlines()
    except FileNotFoundError:
        pass
    else:
        for line in lines:
            try:
                entries.append(_parse_line(line))
            except ValueError:
                continue
    return entries


def clear_entries():
    """Remove all calculations from the history file."""
    with open(HISTORY_FILE, 'w', encoding='utf-8') as file:
        pass


def _parse_line(line):
    """Convert one line of the history file into an entry dictionary.

    Args:
        line: A line in the format 'num1;symbol;num2;result', with or
            without the trailing newline.

    Returns:
        A dict with the keys 'num1', 'symbol', 'num2' and 'result'.
        The operands are kept as text and the result is a float.

    Raises:
        ValueError: If the line does not have exactly four fields or
            if a numeric field is not a valid number.
    """
    parts = line.strip().split(';')
    if len(parts) != 4:
        raise ValueError

    # Convert only to check that the operands are valid numbers
    # (a comma is accepted); the text is kept as typed.
    float(parts[0].replace(",", "."))
    float(parts[2].replace(",", "."))

    return {
        'num1': parts[0],
        'symbol': parts[1],
        'num2': parts[2],
        'result': float(parts[3])
    }
