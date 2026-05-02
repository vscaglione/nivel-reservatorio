from colorama import Fore, Style, init

# Inicializa o colorama para restaurar o estilo automaticamente
init(autoreset=True)

# Lista com os níveis e mensagens
niveis = [
    "Nível 1 - Muito baixo (crítico)",
    "Nível 2 - Baixo",
    "Nível 3 - Médio",
    "Nível 4 - Alto",
    "Nível 5 - Muito alto (alerta)"
]

# Função para definir a cor conforme o nível
def cor_alerta(nivel):
    if nivel == 1:
        return Fore.RED
    elif nivel == 2:
        return Fore.YELLOW
    elif nivel == 3:
        return Fore.GREEN
    elif nivel == 4:
        return Fore.CYAN
    elif nivel == 5:
        return Fore.BLUE
    else:
        return Fore.WHITE  # padrão

# Programa principal
def monitorar_reservatorio(nivel):
    if 1 <= nivel <= 5:
        cor = cor_alerta(nivel)
        print(cor + niveis[nivel - 1] + Style.RESET_ALL)
    else:
        print(Fore.MAGENTA + "Nível inválido!" + Style.RESET_ALL)

# Exemplo de execução
for i in range(1, 6):
    monitorar_reservatorio(i)