from fastapi import FastAPI

app = FastAPI()

#Rota principal
@app.get('/')
def inicio():
    return{'Mensagem': 'Olá, mundo!',
           'Situação': 'Api funcionando!'}

@app.get('/sobre')
def sobre():
    return{'Projeto': 'Minha primeira API'}