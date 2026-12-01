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

usuarios = [
    {'id': 1, 'Nome': 'João'},
    {'id': 2, 'Nome': 'Maria'}
]

@app.get('/usuarios/{usuario_id}')
def buscar_usuario(usuario_id: int):
    return usuarios[usuario_id]



@app.post('/usuarios')
def criar_usuario(id: int, nome: str):
    return {
        'mensagem': 'Usuário criado com sucesso!',
        'id': id,
        'nome': nome
    }