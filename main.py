#APRESENTAÇÃO
print('-' * 30)
print('     CADASTRE UMA PESSOA')
print('-' * 30)

#VARIÁVEIS CONTADORAS PARA RESULTADOS
cont_mais_18 = 0
cont_homem = 0
cont_mulher_menos_20 = 0

#LAÇO WHILE PARA ENTRADA DE DADOS E VALIDAÇÃO
while True:
    while True:
        try:
            idade = int(input('Idade: '))
            if idade >= 0:
                break
            else:
                print('Idade inválida! Digite um número positivo')
        except ValueError:
            print('Digite apenas números.')
    sexo = input('Sexo: [M/F] ').strip().lower()
    while sexo not in ('m', 'f'):
        sexo = input('Digite um sexo válido [M/F]: ').strip().lower()
    continua = input('Quer continuar? [S/N] ').strip().lower()
    while continua not in ('s', 'n'):
        continua_valido = input('Digite um caractere válido entre S/N: ').strip().lower()
        continua = continua_valido

#CONDIÇÕES PARA VALIDAR RESULTADOS
    if idade > 18:
        cont_mais_18 += 1
    if sexo == 'm':
        cont_homem += 1
    if sexo == 'f' and idade < 20:
        cont_mulher_menos_20 += 1

#BREAK, QUANDO O USUÁRIO QUISER PARAR
    if continua == 'n':
        break
    
#RESULTADO FINAL MOSTRADO NA TELA
print(f'''Total de pessoas com mais de 18 anos: {cont_mais_18}
Ao todo temos {cont_homem} homens cadastrados
E temos {cont_mulher_menos_20} mulheres com menos de 20 anos''')
        
            
    
 
