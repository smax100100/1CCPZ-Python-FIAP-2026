# Imagina um sistema que recolha a escolha do usuario
# escolha_usuario
#se...
#0 -----> sair do progama
# 1 ----> entrar no progma
# ------> erro!

escolha_usuario = 0
match escolha_usuario:
    case 0:
        print("sair do progama")
    case 1:
        print("entar no progama")
    case _:
        print("err!!")
        
