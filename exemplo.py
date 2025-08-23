def cab(titulo):
    print('=' * 60)
    print(titulo)
    print('=' * 60)


def escrita_txt():
    cab('1. Escrita de arquivos (.txt)')
    arquivo = 'conta.txt'
    
    with open(arquivo, 'w', encoding='utf8') as f:
       f.write('1 2 3 \n')
       f.write('1 2 3 \n')
       f.write('1 2 3 \n')
         
    print(f'Arquivo {arquivo} criado com sucesso')
    
def leitura_linha_txt():
    cab('2. Leitura da linha de arquivos (.txt)')
    arquivo = 'conta.txt'
    
    try:
        with open(arquivo, 'r', encoding='utf8') as f:
            linhas = f.readlines()
            print(f"total de linhas: {len(linhas)}\n")
            for i, linha in enumerate(linhas, 1 ):
                linha_limpa = linha.strip()
                numeros_str = linha_limpa.split()
                numeros_int = [int(num) for num in numeros_str]
                a, b, c = numeros_int
                calculo = b ** 2 - 4 * a * c
                
                print(f"Linha {i}:")
                print(f"  Variável 'a': {a}")
                print(f"  Variável 'b': {b}")
                print(f"  Variável 'c': {c}")
                print(f" calculo = {b} ** 2 - 4 * {a} * {c}")
                print(f" resultado = {calculo}")
                
                print("-" * 20)
    except FileNotFoundError:
        print(f'Arquivo {arquivo} nao encontrado')
    except UnicodeDecodeError:
        print(f'Arquivo {arquivo} nao pode ser decodificado')
        

leitura_linha_txt()    