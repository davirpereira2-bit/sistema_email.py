dominio_restrito ='@universidade.edu.br'

print('---SISTEMA DE VERIFICAÇÃO DE E-MAIL---')

email = (input('Digite o final do seu e-mail:(Ex:@dominio.com)').lower().strip())

if email == dominio_restrito:
    print(f'Dominio:{dominio_restrito},permitido!Acesso liberado. ')
else:
    print('Seu acesso foi negado!!!!')
