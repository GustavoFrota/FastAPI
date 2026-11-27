from fastapi import FastAPI

app = FastAPI()

#Rota principal
@app.get('/')
def inicio():
    return{'Mensagem': 'Olá, mundo!',
           'Situação': 'Api funcionando!'}