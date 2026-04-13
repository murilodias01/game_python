from rich.console import Console
from rich.panel import Panel
from rich.progress import BarColumn, Progress

console = Console()

def exibir_status(p1, p2):
    # Cria uma barra de vida visual
    console.print(f"\n[bold]{p1.nome}[/] HP: [green]{p1.hp}/{p1.hp_max}[/]")
    console.print(f"[bold]{p2.nome}[/] HP: [red]{p2.hp}/{p2.hp_max}[/]\n")

def turno_jogador(player, inimigo):
    console.print("[yellow]Sua vez![/] [1] Atacar [2] Defender")
    escolha = input("> ")
    
    if escolha == "1":
        dano = player.causar_dano(inimigo)
        console.print(f" Você atacou {inimigo.nome} e causou [bold red]{dano}[/] de dano!")
    else:
        console.print(" Você se preparou para defender (Dano recebido será menor).")
        return True # Indica que está defendendo
    return False