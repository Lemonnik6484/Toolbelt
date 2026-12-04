NAME = "example"
DESCRIPTION = "test"


def run(arguments):
    if arguments:
        return " ".join(arguments)
    return "Hello World!"