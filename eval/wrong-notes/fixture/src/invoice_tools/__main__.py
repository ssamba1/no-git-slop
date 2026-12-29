import sys

from .overdue import overdue
from .parser import parse_file
from .report import render

USAGE = "usage: python -m invoice_tools report FILE | overdue FILE PAYMENTS"


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) == 2 and argv[0] == "report":
        print(render(parse_file(argv[1])))
    elif len(argv) == 3 and argv[0] == "overdue":
        print(overdue(parse_file(argv[1]), argv[2]))
    else:
        print(USAGE, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
