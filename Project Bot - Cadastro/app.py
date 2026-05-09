import openpyxl
import pyperclip
import pyautogui
from time import sleep

# Entrar na planilha
workbook = openpyxl.load_workbook('produtos_ficticios.xlsx')
Sheet_produtos = workbook['Produtos']

# Copiar informações de um campo e colar no seu campo correspondente
for linha in Sheet_produtos.iter_rows(min_row=2):
    # Nome do Produto
    nome_do_produto = linha[0].value
    pyperclip.copy(nome_do_produto)
    pyautogui.click(1401, 364, duration=1)
    pyautogui.hotkey('ctrl', 'v')

    # Descrição
    descricao = linha[1].value
    pyperclip.copy(descricao)
    pyautogui.click(1398, 444, duration=1)
    pyautogui.hotkey('ctrl', 'v')

    # Categoria
    categoria = linha[2].value
    pyperclip.copy(categoria)
    pyautogui.click(1419, 579, duration=1)
    pyautogui.hotkey('ctrl', 'v')

    # Código Produto
    codigo_produto = linha[3].value
    pyperclip.copy(codigo_produto)
    pyautogui.click(1393, 659, duration=1)
    pyautogui.hotkey('ctrl', 'v')

    # Peso
    peso = linha[4].value
    pyperclip.copy(peso)
    pyautogui.click(1392, 749, duration=1)
    pyautogui.hotkey('ctrl', 'v')

    # Dimensções
    dimensoes = linha[5].value
    pyperclip.copy(dimensoes)
    pyautogui.click(1412, 838, duration=1)
    pyautogui.hotkey('ctrl', 'v')

    # Botão Avançar
    pyautogui.click(1397, 907, duration=1)
    sleep(3)

    # Preço
    preco = linha[6].value
    pyperclip.copy(preco)
    pyautogui.click(1386, 382, duration=1)
    pyautogui.hotkey('ctrl', 'v')

    # Quantidade em Estoque
    quantidade_em_estoque = linha[7].value
    pyperclip.copy(quantidade_em_estoque)
    pyautogui.click(1393, 467, duration=1)
    pyautogui.hotkey('ctrl', 'v')

    # Data de Validade
    data_de_validade = linha[8].value
    pyperclip.copy(data_de_validade)
    pyautogui.click(1399, 557, duration=1)
    pyautogui.hotkey('ctrl', 'v')

    # Cor
    cor = linha[9].value
    pyperclip.copy(cor)
    pyautogui.click(1396, 649, duration=1)
    pyautogui.hotkey('ctrl', 'v')

    # Tamanho
    tamanho = linha[10].value
    pyautogui.click(1433, 727, duration=1)

    if tamanho == 'Pequeno':
        pyautogui.click(1420, 764, duration=1)

    elif tamanho == 'Médio':
        pyautogui.click(1431, 792, duration=1)
    else:
        pyautogui.click(1420, 820, duration=1)
    # Se for "Pequeno", clicar em uma pos
    # Se for "Médio" , clicar em uma pos
    # Se for "Grande", clicar em uma pos

    # Material
    material = linha[11].value
    pyperclip.copy(material)
    pyautogui.click(1409, 811, duration=1)
    pyautogui.hotkey('ctrl', 'v')

    # Botão Proximo
    pyautogui.click(1397, 885, duration=1)

    # Fabricante
    fabricante = linha[12].value
    pyperclip.copy(fabricante)
    pyautogui.click(1386, 398, duration=1)
    pyautogui.hotkey('ctrl', 'v')

    # País de Origem
    pais_de_origem = linha[13].value
    pyperclip.copy(pais_de_origem)
    pyautogui.click(1375, 489, duration=1)
    pyautogui.hotkey('ctrl', 'v')

    # Observações
    observacoes = linha[14].value
    pyperclip.copy(observacoes)
    pyautogui.click(1374, 588, duration=1)
    pyautogui.hotkey('ctrl', 'v')

    # Codigo de Barras
    codigo_de_barras = linha[15].value
    pyperclip.copy(codigo_de_barras)
    pyautogui.click(1379, 710, duration=1)
    pyautogui.hotkey('ctrl', 'v')

    # Localizar Armazem
    localizacao_armazem = linha[16].value
    pyperclip.copy(localizacao_armazem)
    pyautogui.click(1387, 794, duration=1)
    pyautogui.hotkey('ctrl', 'v')

    # Botão Concluir
    pyautogui.click(1394, 860, duration=1)

    # Botão COnfirmar Inclusão
    pyautogui.click(1782, 187, duration=1)

    # Botão Iniciar Cadastro NovamenteMarca A
    pyautogui.click(1603, 630, duration=1)
