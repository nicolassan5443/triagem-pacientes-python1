nome = input('qual nome do paciente?')

idade = int(input('qual idade do paciente?'))

altura = float(input('qual altura do paciente?'))

print(f'paciente se chama {nome}, a idade dele é {idade}, a altura dele é {altura:.2f}')

nivel = input('qual nivel da sua dor? verde é comum, amarelo é medio vermelho é alta').strip().lower()

if nivel == 'verde':
    print('sua dor é nivel verde espere por 150 horas')
elif nivel == 'amarelo':
    print('sua dor é nivel amarelo espere por 20 horas')
elif nivel == 'vermelho':
    print('sua dor é nivel vermelho isso é uma emergencia voce sera atendido agora!')