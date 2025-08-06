# Tentar diferentes bibliotecas para criar o Excel
try:
    # Tentar com xlsxwriter
    import xlsxwriter
    import os
    
    # Caminho do arquivo
    output_path = os.path.join('..', 'input', 'produtos_teste.xlsx')
    
    # Criar um novo arquivo Excel
    workbook = xlsxwriter.Workbook(output_path)
    worksheet = workbook.add_worksheet('Produtos')
    
    # Adicionar cabeçalho
    worksheet.write(0, 0, 'ID do Produto')
    
    # Adicionar IDs de produtos
    product_ids = [
        'MLA123456789',
        'MLA987654321',
        'MLA111222333',
        'MLA444555666',
        'MLA777888999',
        'MLA135792468',
        'MLA246813579',
        'MLA369258147',
        'MLAx444444444'  # Este ID causará um erro propositalmente
    ]
    
    # Preencher a planilha
    for i, product_id in enumerate(product_ids):
        worksheet.write(i+1, 0, product_id)
    
    # Fechar o arquivo
    workbook.close()
    print(f'Arquivo Excel criado com sucesso usando xlsxwriter em {output_path}')
    
except ImportError:
    # Se xlsxwriter não estiver disponível, tentar com csv
    import csv
    import os
    
    # Caminho do arquivo
    output_path = os.path.join('..', 'input', 'produtos_teste.csv')
    
    # Adicionar IDs de produtos
    product_ids = [
        'MLA123456789',
        'MLA987654321',
        'MLA111222333',
        'MLA444555666',
        'MLA777888999',
        'MLA135792468',
        'MLA246813579',
        'MLA369258147',
        'MLAx444444444'  # Este ID causará um erro propositalmente
    ]
    
    # Criar arquivo CSV
    with open(output_path, 'w', newline='') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(['ID do Produto'])
        for product_id in product_ids:
            writer.writerow([product_id])
    
    print(f'Arquivo CSV criado com sucesso em {output_path}')
    print('Nota: O sistema pode não aceitar arquivos CSV, mas é uma alternativa se os módulos Excel não estiverem disponíveis.')