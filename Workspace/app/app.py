from flask import Flask, render_template
import requests
from bs4 import BeautifulSoup
import pandas as pd

# LA NACION NO INGRESA FECHA EN LAS PORTADAS DE LAS NOTICIAS

app = Flask(__name__)


def obtener_noticias():
    url = "https://www.lanacion.com.ar/"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36",
        "Accept-Language": "es-ES,es;q=0.9",
    }

    resp = requests.get(url, headers=headers)
    resp.raise_for_status()

    soup = BeautifulSoup(resp.text, "html.parser")

    noticias = []

    titulos = soup.find_all(
        "h2", class_="text ln-text title --prumo --font-medium --font-m-l"
    )

    autores = soup.find_all(
        "span", class_="text ln-text marquee"
    )

    for i, titulo_elem in enumerate(titulos):
        titulo = titulo_elem.get_text(strip=True)
        enlace_elem = titulo_elem.find_parent("a")
        enlace = enlace_elem["href"] if enlace_elem else "#"

        autor = autores[i].get_text(strip=True) if i < len(autores) else "Sin autor"


        noticias.append(
            {"titulo": titulo, "autor": autor, "fecha": "Sin fecha", "enlace": enlace}
        )

    df = pd.DataFrame(noticias)
    return df.to_dict(orient="records")


@app.route("/")
def main():
    noticias = obtener_noticias()
    return render_template("index.html", noticias=noticias)


if __name__ == "__main__":
    app.run(debug=True, port=5400)
