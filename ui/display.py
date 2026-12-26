"""Rich-based display helpers."""

from pathlib import Path

from rich import box
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()


def show_banner(version="1.0"):
    banner_art = r"""⡁⠈⡀⠁⠈⡀⠁⠈⡀⠁⠈⡀⠁⠈⡀⠁⠈⡀⠁⠈⡀⠁⠈⡀⠁⠈⡀⠁⠈⡀⠁⠈⡀⠁⠈⡀⠁⠈⡀⠁⠈⡀⠁⠈⡀⠁⠈⡀⠁⠈⡀⠁⠈⡀⠁⠈⡀⠁⠈⡀⠁⠈⡀⠁⠈⡀⠁⠈⡀⠁⠈⡀⠁⠈⡀⠁⠈⡀⠁⠈⡀⠁⠈⡀⠁⠈⡀⠁⠈⡀⠁⠈⡀⠁⠈⡀⠁⠈⡀⠁
⠄⠂⠀⡀⠁⢀⠀⠁⢀⠀⠁⢀⠀⠁⢀⠀⠁⢀⠀⠁⢀⠀⠁⢀⠀⠁⢀⠀⠁⢀⠀⠁⢀⠀⠁⢀⠀⠁⢀⠀⠁⢀⠀⠁⢀⠀⠁⢀⠀⠁⢀⠀⠁⢀⠀⠁⢀⠀⠁⢀⠀⠁⢀⠀⠁⢀⠀⠁⢀⠀⠁⢀⠀⠁⢀⠀⠁⢀⠀⠁⢀⠀⠁⢀⠀⠁⢀⠀⠁⢀⠀⠁⢀⠀⠁⢀⠀⠁⠀⡈
⠂⠀⠂⠀⠐⠀⠠⠈⠀⢀⠈⠀⡀⠈⠀⡀⠈⠀⡀⠈⠀⡀⠈⠀⡀⠈⠀⡀⠈⠀⡀⠈⠀⡀⠈⠀⡀⠈⠀⡀⠈⠀⡀⠈⠀⡀⠈⠀⡀⠈⠀⡀⠈⠀⡀⠈⠀⡀⠈⠀⡀⠈⠀⡀⠈⠀⡀⠈⠀⡀⠈⠀⡀⠈⠀⡀⠈⠀⡀⠈⠀⡀⠈⠀⡀⠈⠀⡀⠈⠀⡀⠈⠀⡀⠈⠀⡀⠈⡀⠠
⡁⠐⠈⠀⡈⠀⠄⠐⠈⠀⠀⠄⢀⠈⠀⡀⠄⠁⠀⡀⠁⢀⠀⠁⢀⠀⠁⢀⠀⠁⢀⠀⠁⢀⠀⠁⢀⠀⠁⢀⠀⠁⢀⠀⠁⢀⠀⠁⢀⠀⠁⢀⠀⠁⢀⠀⠁⢀⠀⠁⢀⠀⠁⢀⠀⠁⢀⠀⠁⢀⠀⠁⢀⠀⠁⢀⠀⠁⢀⠀⠁⢀⠀⠁⢀⠀⠁⢀⠀⠁⠀⠈⢀⠀⠈⡀⠀⠄⢀⠐
⠄⠐⠀⠁⠀⠠⠀⠂⠀⠂⠁⢀⠀⠄⠂⠀⢀⠀⠁⢀⠠⠀⡀⠁⡀⠀⢁⠀⡀⠁⢀⠀⠁⡀⠀⡁⠀⡀⠁⢀⠀⠁⡀⠀⢁⠀⢀⠁⢀⠀⠁⡀⠀⢁⠀⢀⠁⢀⠀⠁⡀⠀⢁⠀⡀⠁⡀⠀⢁⠀⠠⠈⠀⢀⠈⠀⡀⠈⠀⡀⠈⠀⡀⠈⠀⡀⠈⠀⢀⠁⠈⡀⠄⠀⠁⠀⡀⠂⠀⠄
⠂⠐⠀⠁⠐⠀⠐⠀⠁⡀⠂⢀⠠⠀⠠⠈⠀⢀⠈⠀⠀⡀⠀⠄⠀⡈⠀⠀⡀⠐⠀⠀⠂⠀⠄⠀⠄⠀⠐⠀⢀⠁⠀⠈⠀⢀⠠⠀⠠⠀⠂⠀⠈⠀⡀⠠⠀⡀⠄⠂⠀⠈⠀⠀⡀⠠⠀⠈⠀⠀⠄⠐⠈⠀⠀⠄⢀⠈⢀⠀⠈⡀⠀⡈⠀⡀⠈⡀⠄⠀⠂⠀⡀⠄⠁⠠⠀⠐⠀⠂
⡁⠐⠈⠀⠄⠁⠐⠈⠀⢀⠠⠀⢀⠠⠀⠐⠈⠀⢀⠈⢀⠀⠐⠀⠄⠀⠄⠁⠀⠠⠈⢀⠈⠀⠄⠂⢀⠈⢀⠈⠀⢀⠈⢀⠈⠀⢀⠠⠀⠐⠀⠁⠈⠀⡀⠠⠀⢀⠀⠠⠈⠀⠁⡀⠄⠀⠐⠈⠀⠁⡀⠐⠀⠄⠁⠀⠄⠀⠄⠀⠁⠀⡀⠄⠀⠄⢀⠀⠠⠐⠀⠁⠀⢀⠀⠂⠠⠈⢀⠈
⠄⠐⠀⠂⠀⠂⠐⠀⠈⠀⢀⠠⠀⠀⠄⠂⠐⠀⠠⠀⠠⠀⢈⠀⡀⠂⠀⠄⠁⡀⠄⠀⠄⠂⠀⠄⠀⠄⠀⠄⠈⠀⡀⠀⠄⠈⠀⠀⠠⠈⠀⡈⠀⠁⠀⡀⠐⠀⠀⠄⠐⠈⠀⢀⠀⢈⠀⠐⠈⠀⠀⠄⠂⠀⠂⠁⢀⠐⠀⠈⠀⠁⠀⠀⠄⠂⠀⠠⠀⠄⠐⠀⠁⢀⠀⠂⠀⠂⢀⠐
⠂⠐⠀⠂⠁⠀⠂⠁⠈⢀⠀⡀⠄⠂⠀⠄⠂⠈⠀⠐⠀⠐⠀⢀⠀⠄⠂⠀⠂⠀⡀⠐⠀⡀⠂⠀⠂⠀⠂⠠⠈⠀⡀⠐⠀⡀⠁⠈⢀⠀⠂⢀⠀⢁⠠⠀⠐⠈⠀⠄⠂⠐⠈⠀⢀⠠⠀⠂⢀⠁⠠⠀⠐⠀⠂⠐⠀⠀⠄⠁⠈⢀⠈⠀⠄⠠⠈⠀⠠⠀⠂⠀⡁⠀⡀⠂⠁⠠⠀⠄
⡁⠐⠀⠐⠀⠁⡀⠂⠁⠀⡀⠀⡀⠀⠂⠀⠄⠂⠁⠀⡁⠐⠈⠀⠀⡀⡄⠈⠀⠄⠀⠐⠀⡀⢀⠁⢀⠁⡀⠂⠀⠂⠀⠐⠀⡀⠈⡀⠄⠀⠂⢀⠠⠀⢀⠀⠂⠐⠀⠠⠀⠐⠀⠐⠀⢀⠠⠐⠀⢀⠐⠀⠁⡀⠂⠐⠈⠀⡀⠂⠁⢀⠀⠂⠠⠀⠐⠈⠀⡀⠂⠁⠀⡀⠀⠄⠂⠀⠂⠠
⠄⠐⠈⠀⡈⠀⡀⠀⠂⠁⠀⡀⠄⠀⡁⠠⠀⠄⠂⢁⢤⠲⠒⠚⠒⠀⡞⡦⣐⠀⠈⡀⠂⠀⡀⠠⢀⢀⠀⠄⠈⣀⠈⡀⠄⠠⠀⣀⠠⠐⢈⣀⠀⠠⢀⠀⠂⡀⣁⡀⠂⠁⠀⡁⠠⠀⢀⠀⠄⠀⠄⠀⠁⠀⡀⠂⠀⠂⠀⡀⠂⢀⠀⠂⠀⠂⠁⠀⠂⠀⠠⠐⠀⠠⠐⠀⠐⠈⠀⠐
⠂⡀⠂⠁⠀⡀⠠⠐⠀⠂⠁⠀⠀⠄⢀⠠⠀⢠⡺⢈⠤⢂⠀⡀⢀⠀⡇⠉⠪⡣⠀⡀⠄⠂⠀⡀⢸⣿⣇⠀⢢⣿⡇⢸⡯⠀⡀⣿⠀⣾⡋⠙⠷⢀⣿⠀⣴⡟⠛⠻⢧⠀⠁⠀⡀⠄⠀⠄⠀⠂⢀⠈⠀⠁⠀⠠⠈⠀⠄⠀⠄⠀⠄⠂⠁⠀⠂⠁⢀⠈⢀⠠⠐⠀⠠⠐⠀⠂⠁⢈
⡁⠀⡀⠐⠀⡀⠄⠀⠄⠂⢀⠈⠀⠄⠀⡀⠤⠇⡠⢃⠔⡡⠂⣀⡀⠀⡇⠀⠀⡏⠸⠄⣀⠀⠄⠀⢼⣯⢻⣦⡿⢸⡗⢸⣯⠀⠀⣿⢀⣉⠛⡻⣾⠀⣿⠀⣿⡄⠂⢀⣄⠀⠂⠁⠀⢀⠐⠀⠈⡀⠠⠀⠁⠈⡀⠄⠂⠀⠂⠀⠂⠠⠀⠄⠀⡁⠀⠂⠀⠄⠀⡀⢀⠐⠀⠠⠐⠀⠈⡀
⠄⠀⠄⠐⠀⢀⠀⠄⠠⠀⠠⠀⠂⠀⠂⠀⡝⢀⠃⡆⡜⢠⡫⡮⢺⢕⡅⠀⠄⠀⢀⡰⡃⠐⠀⠐⠸⠷⠀⠿⠁⠼⠇⠌⠻⠷⠾⠋⠄⠛⠷⠶⢛⠀⠿⡀⠊⠻⠶⠟⢃⠐⠀⠐⠈⠀⢀⠀⠁⢀⠠⠐⠈⠀⠀⡀⠠⠈⠀⡈⠀⠄⠠⠐⠀⠀⠄⠁⠀⠂⠀⠄⠀⡀⠐⠀⡀⠂⠁⢀
⠂⠁⢀⠐⠈⠀⢀⠠⠀⠂⠀⠂⢀⠁⠀⠂⣇⠊⠀⠄⠡⠸⡪⣆⢤⡳⠅⢸⠀⡈⡰⠊⠀⠠⠈⠀⠐⢀⣠⣆⡁⢀⢐⣀⠠⠀⢠⣂⣄⣄⡔⠀⢠⣠⡁⠀⡀⣅⠈⠀⢄⡄⢈⣄⣔⣠⠀⣄⣡⣀⡀⡀⠀⠂⢁⣀⡠⠀⡂⠀⠄⢂⣀⢄⠀⢁⠠⠀⢁⠀⢁⠀⠄⠀⠐⠀⡀⠄⠂⢀
⡁⠠⠀⡀⠄⠂⠀⡀⠀⠂⠁⠠⠀⢀⠁⠀⠱⡄⠂⠠⡄⡀⠈⠊⠓⢉⠴⢁⣜⡪⢫⠆⠁⢀⠐⠈⢰⡿⠉⠉⠻⠆⣹⡇⠀⠠⢸⣟⣉⣁⠁⠀⣾⠟⣷⠀⡀⣿⢷⡁⢼⡇⢸⣏⣉⣉⠀⣿⠍⢉⣿⠠⠐⠀⡇⠀⠘⠀⡇⠀⡀⢀⢰⠀⠐⠀⢀⠠⠀⠠⠀⠠⠀⢈⠀⠂⠀⡀⠠⠀
⠄⠠⠀⢀⠀⠄⠂⠀⠐⠀⠂⠀⠂⢀⠠⠈⠀⠱⣂⠠⠊⠠⠤⠁⢠⣴⡾⣿⣿⣿⣷⠀⠐⠀⠀⠄⠸⣷⡁⢈⣤⠄⣺⡇⠈⢀⢸⡿⠉⢉⠀⣱⡿⠶⢿⣇⠀⣿⠈⢿⣾⡇⢹⡏⠉⠉⡀⣿⠟⢿⣏⠀⢀⠈⡆⠀⡡⠀⡇⠀⢀⠀⢸⠀⢀⠈⠀⠀⠠⠐⠀⠐⠀⠠⠀⠐⠀⡀⠄⠈
⠂⠠⠐⠀⢀⠠⠀⠂⠁⢀⠈⢀⠈⠀⠀⡀⠂⢀⠈⠙⠔⡤⣀⡠⣀⣀⠺⠿⢫⣿⠃⢬⠤⠈⢀⠐⠈⠈⡛⠛⡉⠄⠚⠛⠛⠛⠘⢛⠛⠛⠃⠛⢁⠠⠈⠛⠐⠛⠐⠀⠙⢃⠘⢛⠛⡛⠀⡛⠁⡀⠛⠂⡀⠀⠑⠒⠁⠀⠃⠓⠂⠘⠘⠒⠀⢀⠈⠀⠄⠀⠂⠈⢀⠐⠀⠁⡀⢀⠠⠈
⡁⠠⠀⠐⠀⢀⠠⠐⠀⠠⠀⠄⢀⠈⢀⠀⠄⠀⠄⠐⠀⢀⠀⠉⠈⢀⠀⠂⠈⠁⢀⠠⠐⠈⠀⠀⠐⠀⡀⠄⠀⡀⠠⠀⠁⠈⡀⠄⠠⠈⠀⠁⢀⠀⠠⠈⠀⠂⠁⠀⡁⠀⠄⠀⠄⠀⠄⠀⠄⠀⠄⠁⠀⡀⠁⡀⠄⠁⠐⠀⠐⠀⠠⠀⠐⠀⠀⠁⡀⠈⡀⠈⠀⢀⠀⠁⠀⡀⠀⠄
⠄⠠⠐⠀⠈⠀⠀⡀⠄⠂⠀⠄⠀⠄⢀⠠⠀⠂⢀⠐⠀⠠⠀⢈⠀⠠⠀⠂⠁⠠⠀⢀⠀⠄⠀⡁⠀⠁⠀⢀⠠⠀⠠⠀⠁⠠⠀⢀⠠⠐⠈⠀⠠⠀⠂⠀⠂⠐⠀⠁⠀⠠⠐⠀⠐⠀⠐⠀⠐⠀⠄⠂⠁⠀⡀⢀⠀⠐⠈⠀⡈⠀⠐⠀⠁⡀⠁⠠⠀⠄⠀⠄⠁⢀⠠⠈⠀⡀⠐⢀
⠂⡀⠄⠂⠁⠈⠀⢀⠀⠀⠂⠀⠂⠀⠄⠀⠠⠐⠀⢀⠈⠀⠄⠀⠄⠂⠀⠐⠀⠄⠂⠀⠠⠀⠂⠀⠈⡀⠈⠀⢀⠠⠀⠂⠁⢀⠐⠀⠀⡀⠄⠈⢀⠠⠐⠈⠀⠐⠀⠁⠐⠀⡀⠂⠁⠀⡁⠈⠀⠂⠀⠄⠐⠀⢀⠀⠄⠂⠀⠁⠀⠈⢀⠈⢀⠀⠐⠀⠄⠀⠂⠀⠂⠀⡀⠀⠂⠀⠐⠀
⡁⠀⢀⠀⠐⠈⠀⡀⢀⠁⢀⠁⡀⠁⡀⠐⠀⠠⠐⠀⠀⠂⠀⠂⢀⠐⠈⠀⠐⠀⠠⠈⠀⡀⠂⠁⠀⠄⠈⢀⠀⡀⠠⠀⠂⢀⠠⠀⠁⠀⠀⠄⢀⠀⡀⠄⠈⢀⠈⠀⠂⠁⠀⡀⠄⠁⠀⡀⠁⡀⠁⢀⠐⠈⠀⢀⠠⠐⠈⠀⠁⠈⠀⢀⠠⠀⠈⡀⠠⠈⠀⡈⠀⠄⠀⠂⠁⠈⢀⠈
⠄⠐⠀⠀⠂⢀⠁⠀⡀⠠⠀⢀⠀⠄⠀⠄⠁⠀⠄⠀⡁⠀⡁⠐⠀⢀⠐⠈⠀⠈⡀⠀⠂⠀⡀⠂⠁⢀⠐⠀⢀⠀⠄⠐⠀⡀⠀⠄⠈⠀⠁⡀⢀⠀⡀⢀⠐⠀⠠⠈⠀⠐⠀⢀⠀⠐⠀⡀⠄⠀⠐⠀⠀⠄⠂⠀⢀⠀⡀⠂⠁⠀⡁⠀⡀⠀⠁⠀⡀⠐⠀⡀⠄⠂⠐⠀⠂⠁⢀⠠
⠂⠠⠈⢀⠈⠀⠀⠄⠀⠄⠐⠀⠀⠄⠂⠀⠂⠁⠀⠂⠀⠠⠀⠀⠂⢀⠠⠐⠈⠀⢀⠐⠈⠀⢀⠠⠐⠀⢀⠐⠀⠀⠄⠐⠀⠠⠐⠀⠈⠀⠁⠀⡀⢀⠀⡀⠠⠐⠀⠐⠈⠀⠈⠀⡀⠈⢀⠀⢀⠈⢀⠈⠀⠄⠠⠈⠀⠀⡀⠠⠀⠁⢀⠀⡀⠈⠀⠁⠀⡀⠂⠀⢀⠠⠐⠀⠂⠈⠀⢀
⡁⠠⠐⠀⢀⠈⢀⠐⠀⠐⠀⠈⡀⠄⠐⠀⠂⠀⡁⠀⡁⠠⠀⠁⠐⠀⠀⡀⠄⠈⠀⠀⠄⠈⠀⠀⡀⠄⠀⠠⠀⠁⠠⠐⠈⠀⠀⠄⠁⠈⠀⠂⠀⡀⢀⠀⠠⠀⠐⠀⠂⠁⠈⠀⡀⠈⠀⢀⠠⠀⠠⠀⠂⠠⠀⠐⠈⠀⢀⠠⠀⠁⢀⠀⡀⠈⠀⢁⠀⠄⢀⠈⠀⠀⡀⠄⠂⠈⠀⠄
⠄⠀⠄⠐⠀⠀⠄⠀⠂⠁⠀⠁⠀⢀⠀⠂⢀⠁⠀⡀⠀⠄⠀⡁⠐⠈⠀⠀⡀⠐⠈⠀⡀⠂⠁⢀⠀⡀⠈⢀⠀⢁⠀⠄⠀⠂⠁⠀⠄⠁⠐⠀⠁⠀⡀⠠⠐⠀⠈⡀⠄⠂⠁⢀⠠⠀⠁⢀⠀⠠⠀⠐⠀⠄⠂⠐⠀⠈⠀⠀⡀⠈⠀⢀⠀⠈⡀⠄⠀⠄⠀⠠⠈⠀⡀⢀⠠⠈⢀⠐
⠂⠁⠀⠐⠀⠁⡀⠐⠀⡈⠀⠁⠈⠀⡀⠐⠀⠀⠂⠀⠐⠀⠄⠀⠄⠂⠈⠀⡀⠄⠂⠁⠀⢀⠐⠀⢀⠀⠈⠀⡀⠄⠀⠄⠂⠐⠀⠁⡀⠐⠈⠀⠈⡀⠀⠠⠀⡀⠁⠀⠀⡀⠄⢀⠀⠄⠈⠀⡀⠐⠀⠁⠠⠀⡀⠂⠈⠀⢁⠠⠀⠈⡀⠄⠀⠁⠀⠀⠄⠐⠈⠀⡀⠂⠀⡀⢀⠠⠀⠠
⡁⠀⡁⢀⠁⠠⠀⡀⠁⠀⡀⠁⠈⢀⠀⠐⠈⠀⠄⠁⡀⠁⡀⠐⠀⡀⠂⠁⠀⠀⡀⠄⠈⠀⢀⠐⠀⢀⠁⢀⠀⠠⠀⠄⠀⠂⢀⠁⠀⡀⠂⠈⢀⠀⠐⠀⠄⠀⠄⠁⠠⠀⢀⠀⠄⠀⠂⠁⠀⠠⠈⢀⠐⠀⠀⠄⠈⡀⠄⠀⡀⠂⠀⡀⠄⠁⠈⠀⠄⠐⠀⠄⠀⠐⠀⡀⢀⠀⠄⠂"""

    console.print(Panel(
        f"[bold cyan]{banner_art}[/bold cyan]\n"
        f"[dim]♫ Music Filename Normalizer | v{version}[/dim]",
        border_style="cyan",
        box=box.DOUBLE,
        expand=False
    ))



def show_changes_table(changes):
    table = Table(title="Filename Changes", box=box.ROUNDED, show_lines=True)
    table.add_column("Original", style="red")
    table.add_column("Normalized", style="green")
    for src, dst in changes:
        table.add_row(src.name, dst.name)
    console.print(table)


def show_collisions_table(collisions):
    if not collisions:
        return
    table = Table(title="Skipped (collisions)", box=box.ROUNDED)
    table.add_column("File", style="yellow")
    table.add_column("Target", style="dim")
    table.add_column("Reason", style="dim")
    for src, dst, reason in collisions:
        table.add_row(src.name, dst.name, reason)
    console.print(table)


def show_rules_table(rules):
    table = Table(title="Cleaning Rules", box=box.ROUNDED)
    table.add_column("Rule", style="cyan")
    table.add_column("Action", style="white")
    for rule, action in [
        ("Websites",   "Strip URLs, domains, and parenthetical site tags"),
        ("Underscores","Replace with spaces"),
        ("Featuring",  'Normalize to "ft." (lowercase)'),
        ("Brackets",   "Fix spacing around () and []"),
        ("Punctuation","Fix spacing around , and ;"),
        ("Whitespace", "Collapse repeated spaces"),
        ("Extensions", "Preserve extension and its case"),
        ("Metadata",   "Embedded tags are never modified"),
    ]:
        table.add_row(rule, action)
    console.print(table)
    console.print(
        f"\n[dim]TLDs stripped: {', '.join(rules['website_tlds'])}[/dim]"
    )


def show_formats(formats):
    console.print(Panel(
        ", ".join(sorted(formats)),
        title="Supported Audio Formats",
        border_style="cyan",
    ))


def show_history(history):
    if not history:
        console.print("[yellow]No rename history found.[/yellow]")
        return
    for index, batch in enumerate(history, 1):
        console.print(f"\n[cyan]Batch {index}[/cyan] — {batch['date']}")
        for change in batch["changes"]:
            console.print(
                f"  {Path(change['old']).name} "
                f"→ [green]{Path(change['new']).name}[/green]"
            )
            
            