import customtkinter as ctk

ctk.set_appearance_mode('dark')

# Criação das Funções de Funcionalidades


def validar_login():
    usuario = campo_usuario.get()
    senha = campo_senha.get()

    # Verificar se o Usuário é Jhonatan e a senha é 123456
    if usuario == 'jhonatan' and senha == '123456':
        resultado_login.configure(text='Login feito com sucesso!',
                                  text_color='green')
    else:
        resultado_login.configure(text='Login incorreto',
                                  text_color='red')


# Criação da Janela principal
app = ctk.CTk()
app.title('Sistema de Login')
app.geometry('300x300')
# Criação dos Campos

# label
label_usuario = ctk.CTkLabel(app, text='Usuário')
label_usuario.pack(pady=10)

# Entry
campo_usuario = ctk.CTkEntry(app, placeholder_text='Digite seu Usuário')
campo_usuario.pack(pady=10)

# label
label_senha = ctk.CTkLabel(app, text='Senha')
label_senha.pack(pady=10)

# Entry
campo_senha = ctk.CTkEntry(app, placeholder_text='Digite seu Senha', show='*')
campo_senha.pack(pady=10)

# Button
botao_login = ctk.CTkButton(app, text='Login', command=validar_login)
botao_login.pack(pady=10)

# Campo feedback de login
resultado_login = ctk.CTkLabel(app, text='')
resultado_login.pack(pady=10)

# Iniciar a Aplicação
app.mainloop()
