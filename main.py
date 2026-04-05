import os

def renomear_arquivos(pasta, prefixo):
    # Verifica se a pasta existe
    if not os.path.exists(pasta):
        print("Pasta não encontrada.")
        return

    # Lista todos os arquivos da pasta (ignora subpastas)
    arquivos = [f for f in os.listdir(pasta) if os.path.isfile(os.path.join(pasta, f))]

    if len(arquivos) == 0:
        print("Nenhum arquivo encontrado na pasta.")
        return

    print(f"\n{len(arquivos)} arquivo(s) encontrado(s). Renomeando...\n")

    for contador, nome_antigo in enumerate(sorted(arquivos), start=1):
        extensao = os.path.splitext(nome_antigo)[1]  # ex: .jpg, .pdf
        novo_nome = f"{prefixo}_{contador:03d}{extensao}"  # ex: foto_001.jpg

        caminho_antigo = os.path.join(pasta, nome_antigo)
        caminho_novo = os.path.join(pasta, novo_nome)

        os.rename(caminho_antigo, caminho_novo)
        print(f"{nome_antigo} → {novo_nome}")

    print("\nConcluído!")


# Programa principal
print("=== Renomeador de Arquivos ===\n")

pasta = input("Caminho da pasta: ")
prefixo = input("Prefixo para os arquivos (ex: foto, documento): ")

renomear_arquivos(pasta, prefixo)