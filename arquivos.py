''' 
Leitura de aruquivos

-arquivos de texto (.txt)
-(.csv)
-(.bin)


'''
import csv #trabalhar com arquivos .csv
import os #manipular arquivos no sistema
import struct #trabalhar com dados binários estruturados

'''
Leitura de arquivos de texto

'''

def cab(titulo):
    print('=' * 60)
    print(titulo)
    print('=' * 60)

def escrita_txt():
    cab('1. Escrita de arquivos (.txt)')
    arquivo = 'exemplo.txt'
    
    with open(arquivo, 'w', encoding='utf8') as f:
       f.write('Primeira Linha do arquivo \n')
       f.write('Segunda linha com acentos: á é í ó ú \n')
       f.write('Terceira linha: 123 \n')
       f.write('última linha, com acéntos \n')
    
    print(f'Arquivo {arquivo} criado com sucesso')
    
# escrita_txt()

def leitura_txt():
    cab('2. Leitura de arquivos (.txt)')
    arquivo = 'exemplo.txt'
    
    try:
        with open(arquivo, 'r', encoding='utf8') as f:
            conteudo_complexo = f.read()
            print(conteudo_complexo)
        print(f'Arquivo {arquivo} lido com sucesso')
    except FileNotFoundError:
        print(f'Arquivo {arquivo} nao encontrado')
    except UnicodeDecodeError:
        print(f'Arquivo {arquivo} nao pode ser decodificado')
leitura_txt()

def leitura_linha_txt():
    cab('3. Leitura da linha de arquivos (.txt)')
    arquivo = 'exemplo.txt'
    
    try:
        with open(arquivo, 'r', encoding='utf8') as f:
            linhas = f.readlines()
            print(f"total de linhas: {len(linhas)}\n")
            for i, linha in enumerate(linhas, 1 ):
                print(f"{i} : '{linha.strip()}'")
    except FileNotFoundError:
        print(f'Arquivo {arquivo} nao encontrado')
    except UnicodeDecodeError:
        print(f'Arquivo {arquivo} nao pode ser decodificado')
    
leitura_linha_txt()