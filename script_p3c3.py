import requests
from bs4 import BeautifulSoup
import csv

# ---------------------------------- FONCTIONS -------------------------------------------
def getPage(url):
    return requests.get(url).content

def getElements(page):
    soup = BeautifulSoup(page, "html.parser")
    return soup.find_all("li", class_="gem-c-document-list__item")

def getResultats(elements):
    resultats = [] 
    for element in elements:
        titre = element.find("a", class_="govuk-link")
        description = element.find("p", class_="gem-c-document-list__item-description")
        donnee = (titre.string, description.string)
        resultats.append(donnee)
    return resultats

def writeFileCSV(name_of_file, header, resultats):
    with open(name_of_file, "w", newline="", encoding="utf-8") as fichier_csv:
        writer = csv.writer(fichier_csv, delimiter=",")
        writer.writerow(header)
        for donnee in resultats:
            writer.writerow(donnee)

# ---------------------------------- PROGRAMME -------------------------------------------
page = getPage("https://www.gov.uk/search/news-and-communications")
elements = getElements(page)
resultats = getResultats(elements)
writeFileCSV("data.csv", ["titre", "description"], resultats)
