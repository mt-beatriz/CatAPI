from flask import Flask, render_template
import requests

API_KEY = 'live_efcpNVwdrAhnaDnhrwaQBxMvphhuuqzCquH48NKRGm4NEabTCBmXo6793Ej8sBoE'
BASE_URL = 'https://api.thecatapi.com/v1/images/search'

app = Flask(__name__)


@app.route('/')
def home():
    return render_template('index.html', Titulo= "API Imagens")

@app.route('/cadastro')
def cadastro():
    acesso = {'x-api-key': API_KEY}
    solicitacao = requests.get(BASE_URL, headers=acesso)
    dados = solicitacao.json()
    imagemdogato = dados[0]['url']
    return render_template('cadastro.html', Titulo= "API Imagens - Cadastro", imagem= imagemdogato)

@app.route('/galeria')
def galeria():
    return render_template('galeria.html', Titulo= "API Imagens - Galeria")


if __name__ == '__main__':
    app.run()
