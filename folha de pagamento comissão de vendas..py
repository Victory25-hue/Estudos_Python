nome_vendedor = 'Ana'
salario_base = 1600.00
total_vendas = 4500.00
percentual_comissao = 0.05
meta_batida = True
valor_comissao= percentual_comissao * total_vendas

if meta_batida:
    bonus = 200.00
else:
    bonus = 0.00

salario_total = valor_comissao + salario_base + bonus

    

tipo_salario = type(salario_total)
tipo_meta = type(meta_batida)
tipo_bonus = type (bonus)

print(f"{nome_vendedor}")
print(f"{salario_base:.2f}")
print(f"{bonus:.2f} | type = {tipo_bonus}")
print(f"{valor_comissao:.2f}")
print(f"{meta_batida} | type = {tipo_meta}")
print (f"{salario_total:.2f} | type ={tipo_salario}")



