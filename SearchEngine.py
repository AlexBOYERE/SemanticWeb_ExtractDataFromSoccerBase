import requests
from bs4 import BeautifulSoup

def get_content_by_url(url):
    response = requests.get(url)

    print(response)

    if response.ok:
        soup = BeautifulSoup(response.content, 'html.parser')
        content = ''

        print(soup.prettify())

        return content
    else:
        return print('Fail :/')

# get_content_by_url('web_1.0_output/classement.html')

# Scrap test
# get_content_by_url('http://books.toscrape.com/')

def r1_anwer():
    # Cibler le fichier "classement.html"
    # Analyser la structure HTML -> Première ligne du tableau tbody tr (attention à pas prendre l'en-tête)
    # Extraire l'information : la fonction doit récupérer le contenu texte (il n'y a pas d'id, récupérer le td)
    # Fournir le contenu dans notre SearchEngine.html

    print('R1 answer')


