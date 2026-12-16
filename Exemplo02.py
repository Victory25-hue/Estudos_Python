codigo_produto = 104
nome_produto = "Teclado USB"
preco_unitario = 79.90
quantidade_estoque = 25
produto_ativo = True
valor_total_estoque = (preco_unitario*quantidade_estoque)

tipo_preco = type(preco_unitario)
tipo_quantidade = type(quantidade_estoque)
tipo_valor = type(valor_total_estoque)

print(f"Produto: {nome_produto} (Cód. {codigo_produto})")
print(f"Preço: R$ {preco_unitario:.2f} | Type: {tipo_preco}")
print(f"Estoque: {quantidade_estoque} un. | Type: {tipo_quantidade}")
print(f"Ativo para venda: {produto_ativo}")
print(f"Valor Total Estoque: R$ {valor_total_estoque:.2f} | Type: {tipo_valor}")

