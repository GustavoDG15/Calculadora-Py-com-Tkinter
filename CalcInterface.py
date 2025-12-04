from tkinter import *

lista = []

def operacao():
    n1 = n2 = ''
    operador = None
    pos_op = None#indica posição do operador

    for i, v in enumerate(lista):
        if v in ['+', '-']:
            pos_op = i
            operador = v
            break

    if operador is None:
        return 
    
    for i, v in enumerate(lista):
        if i < pos_op:
            n1 += v

        elif i > pos_op:
            n2 += v

    if operador == '+':
        return soma(int(n1), int(n2))
    
    elif operador == '-':
        return subtrai(int(n1), int(n2))
    
def subtrai(n1, n2):
    resultado = n1-n2
    lista.clear()
    lista.append(str(resultado))
    texto['text'] = ''.join(lista)

    
def soma(n1, n2):
    resultado = n1+n2
    lista.clear()
    lista.append(str(resultado))
    texto['text'] = ''.join(lista)

def remove():
    if lista:
        lista.pop()
    texto['text'] = ''.join(lista)

def add(parametro):
    lista.append(parametro)
    texto['text'] = ''.join(lista)

#criando janela
janela = Tk()
janela.title('PyCalc')

#botões na tela
botao1 = Button(janela, text=' 1 ', command=lambda: add('1'))
botao1.grid(column=0, row=2)
botao2 = Button(janela, text=' 2 ', command=lambda: add('2'))
botao2.grid(column=1, row=2)
botao3 = Button(janela, text=' 3 ', command=lambda: add('3'))
botao3.grid(column=2, row=2)

botao4 = Button(janela, text=' 4 ', command=lambda: add('4'))
botao4.grid(column=0, row=3)
botao5 = Button(janela, text=' 5 ', command=lambda: add('5'))
botao5.grid(column=1, row=3)
botao6 = Button(janela, text=' 6 ', command=lambda: add('6'))
botao6.grid(column=2, row=3)

botao7 = Button(janela, text=' 7 ', command=lambda: add('7'))
botao7.grid(column=0, row=4)
botao8 = Button(janela, text=' 8 ', command=lambda: add('8'))
botao8.grid(column=1, row=4)
botao9 = Button(janela, text=' 9 ', command=lambda: add('9'))
botao9.grid(column=2, row=4)

botao0 = Button(janela, text=' 0 ', command=lambda: add('0'))
botao0.grid(column=1, row=5)

botao_Igual = Button(janela, text=' = ', command=operacao)
botao_Igual.grid(column=2, row=1)

botao_soma = Button(janela, text=' + ', command=lambda: add('+'))
botao_soma.grid(column=0, row=1)

botao_subtrai = Button(janela, text=' - ', command=lambda: add('-'))
botao_subtrai.grid(column=1, row=1)

botao_remove = Button(janela, text=' <- ', command=remove)
botao_remove.grid(column=3, row=1)

texto = Label(janela, text='', width=20, anchor='e')
texto.grid(column=4, row=0, columnspan=1)

janela.mainloop()