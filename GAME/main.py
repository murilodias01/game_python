from jogo import iniciar_historia, loop_jogo
from colorama import init

init(autoreset=True)

def main():
    heroi, vilao = iniciar_historia()
    loop_jogo(heroi, vilao)

if __name__ == "__main__":
    main()