from random import randint
import gradio

def password_generate(size, having_special_caracters = False, having_upper_case = False):
    special_caracters = '!@#$%&*_+?/[]'
    caracters = 'abcdefghijklmnopqrstuvxwyz'
    password = ''

    if having_special_caracters:
        caracters += special_caracters
    if having_upper_case:
        caracters += caracters.upper()

    while len(password) < size:
        choice_caracter = randint(0, len(caracters) -1)
        password += caracters[choice_caracter]
    
    return password


interface = gradio.Interface(
    fn=password_generate,
    inputs=[
        gradio.Number(label="Tamanho da Senha", minimum=1, value=1),
        gradio.Checkbox(label="Incluir Caracteres Especiais"),
        gradio.Checkbox(label="Incluir Letras Maiusculas")
    ],
    outputs=[
        gradio.Textbox(label="Senha Gerada")
    ],
    title="Gerador de Senha",
    description="Gere uma senha forte usando o Gradio + Python",
    theme="default"
)

interface.launch()
    