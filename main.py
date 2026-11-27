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

@app.get('/usuarios')
def usuarios():
    return[
        {'id': 1, 'nome': 'João'},
        {'id': 2, 'nome': 'Maria'}
    ]

@app.get('/usuarios/{usuario_id}')
def buscar_usuario(usuario_id: int):
    return {'Mensagem': 'Usuário encontrado!',
            'id': usuario_id,
            'nome': 'João'
            }

@app.post('/usuarios')
def criar_usuario(id: int, nome: str):
    return {
        'mensagem': 'Usuário criado com sucesso!',
        'id': id,
        'nome': nome
    }