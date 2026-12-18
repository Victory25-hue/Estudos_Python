nome=input("Insira seu nome: ")
idade=int(input("Insira sua idade: "))
peso=float(input("Insira seu peso: "))
altura=float(input("Insira sua altura: "))
tipo_sanguineo=str(input("Insira seu tipo sanguíneo: "))
convenio=input("Insira seu convênio: ")
setor="Pronto Atendimento"
temperatura_corporal=float(input("Inserir temperatura corporal: "))
pressao_sistolica_diastolica=int(input("Insira a pressão: "))
senha=25

IMC=(peso/(altura**2))

print("Setor: %s | Senha: %d | Convênio: %s" %(setor,senha,convenio))
print("Paciente: %s | Idade: %d" %(nome,idade))
print("Peso: %.2f | Altura: %.2f | Massa Corporal: %.2f" %(peso,altura,IMC))
print("Temperatura Corporal: %.2f | Pressão: %d | Tipo Sanguíneo: %s" %(temperatura_corporal,pressao_sistolica_diastolica,tipo_sanguineo))
print("\n\"Paciente necessita de atenção à pressão\"")
