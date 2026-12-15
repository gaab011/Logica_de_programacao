# SISTEMA DE CONTROLE DE ACECESSO
# Essa atividade tem como objetivo desenvolver estruturas
# condicionais aninhadas.
usuario = input("Usuário: ")
senha = input("Senha fictícia: ")
ativo = input("Ativo (s/n):").strip().lower()

if usuario == "admin" and senha == "1234":
    if ativo == "s":
        print("Acesso autorizado")
    else:
        print("Acesso bloqueado")

else:
    print("Credenciais inválidas")
    