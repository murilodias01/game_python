import time
from rich.console import Console
from personagens import Personagem
from batalha import exibir_status, turno_jogador

console = Console()

def iniciar_historia():
    console.print(Panel.fit("BEM-VINDO AO REINO DIGITAL", style="bold magenta"))
    nome = console.input("[bold cyan]Qual o nome do seu Herói?[/] ")
    
    player = Personagem(nome, hp=100, ataque=20, defesa=10)
    ia = Personagem("IA Maligna", hp=80, ataque=18, defesa=5)
    
    console.print(f"\n[italic]Um portal se abre... A {ia.nome} desafia {player.nome}![/]\n")
    return player, ia

def loop_jogo(player, ia):
    while player.esta_vivo() and ia.esta_vivo():
        exibir_status(player, ia)

        defendendo = turno_jogador(player, ia)
        
        if not ia.esta_vivo():
            console.print(Panel("[bold green]VITÓRIA! A IA foi neutralizada.[/]"))
            break

        time.sleep(1)
        console.print(f"\n[red]Turno da {ia.nome}...[/]")
        dano_ia = ia.causar_dano(player)
        
        if defendendo:
            dano_ia //= 2
            console.print(f" Sua defesa absorveu parte do impacto!")
            
        player.hp -= dano_ia
        console.print(f" {ia.nome} causou [bold]{dano_ia}[/] de dano em você!")

        if not player.esta_vivo():
            console.print(Panel("[bold red]GAME OVER. A IA dominou o sistema.[/]"))