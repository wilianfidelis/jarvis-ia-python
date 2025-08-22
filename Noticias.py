import requests
from bs4 import BeautifulSoup


class Noticias:
    def __init__(self):
        self.url = 'https://news.google.com/news/rss?ned=pt_br&gl=BR&hl=pt'

    def obter_noticias(self):
        # Obtém o conteúdo do feed RSS
        site = requests.get(self.url)
        noticias = BeautifulSoup(site.text, 'xml')

        # Lista para armazenar as mensagens das notícias
        mensagens = []

        # Itera sobre os itens no feed RSS (limitado às primeiras 5 notícias)
        for item in noticias.findAll('item')[:5]:
            titulo = item.title.text
            mensagens.append(titulo)

        return mensagens
