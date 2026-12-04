import argparse
import importlib
import pkgutil
from pathlib import Path

TOOLS_DIR = Path(__file__).resolve().parent / "tools"

def discover_tools():
    return {
        module.name: f"tools.{module.name}"
        for module in pkgutil.iter_modules([str(TOOLS_DIR)])
        if not module.name.startswith("_")
    }


def run_tui(screen, tools):
    from curses import wrapper

    screen.clear()

    for i, (name, path) in enumerate(sorted((tools.items()))):
        module = importlib.import_module(path)
        description = getattr(module, "DESCRIPTION", "")
        screen.addstr(0, i, f"{name} - {description}" if description else name)




def main(argv=None):
    parser = argparse.ArgumentParser(description="All tools you need")
    parser.add_argument("-l", "--list", action="store_true", help="list available tools")
    parser.add_argument("command", nargs="?", help="tool name to run")
    parser.add_argument("arguments", nargs=argparse.REMAINDER, help="arguments passed to the tool")
    options = parser.parse_args(argv)

    tools = discover_tools()

    if options.list:
        for name, path in sorted(tools.items()):
            module = importlib.import_module(path)
            description = getattr(module, "DESCRIPTION", "")
            print(f"{name} - {description}" if description else name)
        return 0

    if options.command:
        path = tools.get(options.command)
        if path is None:
            print("Unknown tool: {}".format(options.command))
            return 2

        module = importlib.import_module(path)
        result = module.run(options.arguments)
        if result is not None:
            print(result)
        return 0

    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())