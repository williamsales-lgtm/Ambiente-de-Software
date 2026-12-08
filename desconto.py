def calcular_total(valor):
    if valor <= 0:
        raise ValueError('O valor nao pode ser negativo ou igual a zero.')
    
    if valor >= 500:
        valor_com_desconto = valor * 0.8
        return valor_com_desconto
    
    if valor < 100:
        return valor
        
    if valor >= 100:
        valor_com_desconto = valor * 0.9
        return valor_com_desconto