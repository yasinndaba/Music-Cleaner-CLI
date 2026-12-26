"""Interactive menu and action flows."""

from pathlib import Path

from rich import box
from rich.panel import Panel
from rich.prompt import Confirm, Prompt
from rich.progress import track
from rich.table import Table

from core.file_manager import (
    apply_changes,
    load_history,
    plan_changes,
    record_history,
    undo_last,
)
from core.normalizer import load_rules, normalize_filename
from core.scanner import get_music_files
from ui.display import (
    console,
    show_banner,
    show_changes_table,
    show_collisions_table,
    show_formats,
    show_history,
    show_rules_table,
)

VERSION = "1.0"


def _scan_flow():
    rules = load_rules()

    raw = Prompt.ask("Enter music folder path").strip()
    if not raw:
        console.print("[yellow]No path provided.[/yellow]")
        return
    folder = Path(raw).expanduser()
    if not folder.is_dir():
        console.print("[red]Invalid folder path.[/red]")
        return

    files = get_music_files(folder, set(rules["audio_formats"]))
    if not files:
        console.print("[yellow]No supported music files found.[/yellow]")
        return

    console.print(f"[cyan]Scanning {len(files)} files…[/cyan]")

    console.print(Panel(
        "[bold yellow]Warning:[/bold yellow] Stripping artist names removes "
        "everything before the first ` - ` separator "
        "([cyan]Artist - Song[/cyan] → [green]Song[/green]).\n"
        "Songs with the same title from different artists can collide. "
        "Existing files are never overwritten; colliding files are skipped.",
        title="Strip artist names?",
        border_style="yellow",
    ))
    strip_artist = Confirm.ask(
        "Also strip artist names?", default=False
    )

    changes, collisions = plan_changes(
        files, rules, strip_artist=strip_artist
    )

    if collisions:
        show_collisions_table(collisions)

    if not changes:
        console.print("[green]All filenames are already clean.[/green]")
        return

    show_changes_table(changes)
    console.print(f"\n[cyan]{len(changes)} files ready.[/cyan]")
    if not Confirm.ask("Apply these changes?"):
        console.print("[yellow]Cancelled.[/yellow]")
        return

    renamed, failed = apply_changes(
        track(changes, description="Renaming…")
    )
    record_history(renamed)

    console.print(f"\n[green]Renamed {len(renamed)} files.[/green]")
    if failed:
        console.print(f"[red]{len(failed)} failed:[/red]")
        for src, dst, reason in failed:
            console.print(f"  {src.name} → {dst.name}: {reason}")


def _preview_flow():
    rules = load_rules()
    console.print("\n[bold cyan]Preview[/bold cyan]")
    samples = [
        "At_Faul_(ft._Felly).mp3",
        "Smile_Ft._Gloria_Carter.mp3",
        "Song_(DawnFoxes.com).mp3",
        "Track http://example.com - Remix.flac",
        "Hello(Official)Artist,Other.ogg",
        "Song featuring Someone.MP3",
    ]
    for name in samples:
        result = normalize_filename(name, rules)
        console.print(f"{name} → [green]{result}[/green]")


def _rules_flow():
    show_rules_table(load_rules())


def _formats_flow():
    show_formats(load_rules()["audio_formats"])


def _history_flow():
    show_history(load_history())


def _undo_flow():
    history = load_history()
    if not history:
        console.print("[yellow]Nothing to undo.[/yellow]")
        return
    last = history[-1]
    console.print(
        f"[cyan]Last batch: {len(last['changes'])} changes "
        f"({last['date']})[/cyan]"
    )
    if not Confirm.ask("Undo this batch?"):
        return
    restored, failed, total = undo_last()
    console.print(f"[green]Restored {len(restored)} of {total}.[/green]")
    if failed:
        console.print(f"[red]{len(failed)} failed:[/red]")
        for src, dst, reason in failed:
            console.print(f"  {src.name}: {reason}")


def run():
    while True:
        console.clear()
        show_banner(VERSION)

        menu = Table(box=box.ROUNDED, show_header=False)
        menu.add_column("Option", style="cyan", width=8)
        menu.add_column("Description", style="white")
        for number, desc in [
            ("1", "Scan and normalize a folder"),
            ("2", "Preview rules on sample names"),
            ("3", "Show cleaning rules"),
            ("4", "Show supported formats"),
            ("5", "View rename history"),
            ("6", "Undo last batch"),
            ("0", "Exit"),
        ]:
            menu.add_row(f"[{number}]", desc)
        console.print(menu)

        choice = Prompt.ask(
            "\nSelect an option",
            choices=["0", "1", "2", "3", "4", "5", "6"],
        )

        if choice == "1":
            _scan_flow()
        elif choice == "2":
            _preview_flow()
        elif choice == "3":
            _rules_flow()
        elif choice == "4":
            _formats_flow()
        elif choice == "5":
            _history_flow()
        elif choice == "6":
            _undo_flow()
        elif choice == "0":
            console.print("[cyan]Goodbye![/cyan]")
            return

        Prompt.ask("\nPress Enter to return to menu", default="")