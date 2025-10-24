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
    inputs=["number", "checkbox", "checkbox"],
    outputs=["textbox"],
    title="Gerador de Senha",
    description="Gere uma senha forte usando o Gradio + Python",
    theme="default"
)

interface.launch()
    