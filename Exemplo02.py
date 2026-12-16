codigo_produto = 104
nome_produto = "Teclado USB"
preco_unitario = 79.90
quantidade_estoque = 25
produto_ativo = True

tipo_preco = type(preco_unitario)
tipo_quantidade = type(quantidade_estoque)

print(f"Produto: {nome_produto} (Cód. {codigo_produto})")
print(f"Preço: R$ {preco_unitario:.2f} | Tipo: {tipo_preco}")
print(f"Estoque: {quantidade_estoque} un. | Tipo: {tipo_quantidade}")
print(f"Ativo para venda: {produto_ativo}")
