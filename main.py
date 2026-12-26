"""Entry point for music-cleaner."""

from ui.display import console
from ui.menu import run


if __name__ == "__main__":
    try:
        run()
    except KeyboardInterrupt:
        console.print("\n[yellow]Exiting safely.[/yellow]")
    except EOFError:
        console.print("\n[yellow]Input closed.[/yellow]")