import tkinter as tk

def submit():
    #RECUPERA OS DADOS NO CAMPO DE ENTRADA
    nome = nome_entry.get()
    email = email_entry.get()

    #IMPRIME OS DADOS NO CONSOLE
    print('Nome:', nome)
    print('Email:', email)

#CRIA A JANELA PRINCIPAL
root = tk.Tk()
root.title('Formulario de Inscrição')

#CRIA UM FRAME PARA CONTER OS WIDGETS
frame = tk.Frame(root)
frame.pack(padx=10, pady=10)

#CAMPO DE ENTRADA PARA 'NOME'
nome_entry = tk.Entry(frame)
nome_entry.grid(row=0, column=1)

#CAMPO DE ENTRADA PARA 'EMAIL'
email_entry = tk.Entry(frame)
email_entry.grid(row=1, column=1)

#BOTAO DE SUBMISSÃO
submit_button = tk.Button(frame, text='Enviar', command=submit)
submit_button.grid(row=2, columnspan=2, pady=10)

#INICIALIZAR O LOOP DA GUI
root.mainloop()
