senha = input('Digite uma senha para validar a sua foça: ')

def validador_de_senhas(senha):

  maiuscula = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
  minuscula = 'abcdefghijklmnopqrstuvwxyz'
  carcteres_especiaias = '!@#$%¨&*)(_-=+/*\|.,:;][}{'
  numeros = '1234567890'

  # como validar se tem 8 caracteres
  # como validar se tem todas as exigencias
  # any retona true se qualquer condiçao for atingida
  tem_maiuscula = any( letra in maiuscula for letra in senha)
  tem_minuscula = any( letra in minuscula for letra in senha)
  tem_caracteres = any( caracteres in carcteres_especiaias for caracteres in senha)
  tem_minuscula = any( num in numeros for num in senha)
  tamanho_ok = len(senha) >= 8
  
  if tem_maiuscula and tem_minuscula and tem_caracteres and tem_caracteres and tamanho_ok:
    return 'senha forte'
  else:
    return 'senha fraca'
  

print(f'A senha {senha} é uma senha {validador_de_senhas(senha)}!')