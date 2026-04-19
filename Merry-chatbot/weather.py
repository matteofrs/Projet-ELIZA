# weather.py — Récupération et formatage de la météo en temps réel

# Ce fichier a UNE seule responsabilité :
# interroger l'API OpenWeatherMap et formater les données météo
# pour qu'elles puissent être injectées dans le contexte de Mistral.

# POURQUOI INJECTER LA MÉTÉO DANS MISTRAL ?
# Sans ce fichier, Mistral répond depuis ses données d'entraînement.
# Il ne sait pas qu'il pleut à Lyon aujourd'hui.
# Avec ce fichier, on glisse une "note" à Mistral avant sa réponse :
#   "[Météo actuelle à Lyon : 14°C, pluie légère 🌧️, vent 18 km/h]"
# Mistral lit cette note et adapte naturellement ses recommandations.
# C'est ce qu'on appelle du RAG léger (Retrieval-Augmented Generation).

# FLUX DE CE MODULE :
#
#   bot.py détecte "Lyon" dans le message
#        │
#        ▼
#   detect_city_in_message("Que faire à Lyon ?") → "lyon"
#        │
#        ▼
#   get_weather("lyon") → {"temperature": 14, "description": "pluie légère", ...}
#        │
#        ▼
#   format_weather_for_mistral(weather_data)
#        → "[Météo actuelle à Lyon : 14°C (ressenti 12°C), pluie légère 🌧️, ...]"
#        │
#        ▼
#   Injecté dans le system_prompt → envoyé à Mistral



import re                 
import requests           
import os                 
from dotenv import load_dotenv

load_dotenv()

WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")

if not WEATHER_API_KEY:
    print(
        "[WARNING weather.py] WEATHER_API_KEY est absente du fichier .env. "
        "Les appels météo échoueront."
    )

# Correspondance nom utilisateur → format API OpenWeatherMap
CITY_NAME_MAP = {
    "paris":       "Paris,FR",
    "marseille":   "Marseille,FR",
    "lyon":        "Lyon,FR",
    "toulouse":    "Toulouse,FR",
    "nice":        "Nice,FR",
    "nantes":      "Nantes,FR",
    "montpellier": "Montpellier,FR",
    "strasbourg":  "Strasbourg,FR",
    "bordeaux":    "Bordeaux,FR",
    "lille":       "Lille,FR",
}

# Traduction des descriptions météo anglaises → françaises
WEATHER_TRANSLATIONS = {
    "clear sky":            "ciel dégagé",
    "few clouds":           "quelques nuages",
    "scattered clouds":     "nuages épars",
    "broken clouds":        "nuageux",
    "overcast clouds":      "ciel couvert",
    "shower rain":          "averses",
    "rain":                 "pluie",
    "light rain":           "pluie légère",
    "moderate rain":        "pluie modérée",
    "heavy intensity rain": "pluie forte",
    "thunderstorm":         "orage",
    "snow":                 "neige",
    "light snow":           "neige légère",
    "mist":                 "brume",
    "fog":                  "brouillard",
    "haze":                 "brume sèche",
    "drizzle":              "bruine",
}


# FONCTION PRINCIPALE : get_weather

def get_weather(city_name: str) -> dict | None:
    """
    Récupère la météo actuelle pour une ville via l'API OpenWeatherMap.

    :param city_name: Nom de la ville, insensible à la casse.
                      Exemples : "Paris", "LYON", "bordeaux"
    :return: Un dictionnaire avec les clés :
               - city (str)        : nom officiel retourné par l'API
               - temperature (int) : température en °C
               - feels_like (int)  : ressenti thermique en °C
               - description (str) : description météo en français
               - humidity (int)    : humidité en %
               - wind_speed (int)  : vitesse du vent en km/h
               - icon (str)        : emoji représentatif
             Retourne None si la ville n'est pas supportée ou si l'API échoue.
    """
    city_key = city_name.lower().strip()

    if city_key not in CITY_NAME_MAP:
        return None

    city_query = CITY_NAME_MAP[city_key]

    url = (
        f"https://api.openweathermap.org/data/2.5/weather"
        f"?q={city_query}"
        f"&appid={WEATHER_API_KEY}"
        f"&units=metric"
        f"&lang=en"
    )

    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        data = response.json()

        temp         = round(data["main"]["temp"])
        feels_like   = round(data["main"]["feels_like"])
        raw_desc     = data["weather"][0]["description"]
        description  = WEATHER_TRANSLATIONS.get(raw_desc, raw_desc)
        humidity     = data["main"]["humidity"]
        wind_speed   = round(data["wind"]["speed"] * 3.6)  # m/s → km/h
        icon         = _get_weather_icon(raw_desc)

        return {
            "city":        data["name"],
            "temperature": temp,
            "feels_like":  feels_like,
            "description": description,
            "humidity":    humidity,
            "wind_speed":  wind_speed,
            "icon":        icon,
        }

    except requests.exceptions.Timeout:
        print(f"[WEATHER] ⏱️ Timeout pour {city_name} — OpenWeatherMap trop lent")
        return None
    except requests.exceptions.HTTPError as e:
        print(f"[WEATHER] ❌ Erreur HTTP pour {city_name} : {e}")
        return None
    except requests.exceptions.ConnectionError:
        print("[WEATHER] ❌ Impossible de joindre OpenWeatherMap (connexion)")
        return None
    except KeyError as e:
        print(f"[WEATHER] ❌ Clé manquante dans la réponse JSON : {e}")
        return None


# FORMATAGE POUR MISTRAL

def format_weather_for_mistral(weather: dict) -> str:
    """
    Formate les données météo en une phrase courte pour injection dans le prompt.

    Le format entre crochets signale à Mistral que c'est une donnée
    contextuelle externe (pas une instruction de comportement).

    :param weather: Dictionnaire retourné par get_weather().
    :return: Chaîne formatée, ex :
             "[Météo actuelle à Lyon : 14°C (ressenti 12°C), pluie légère 🌧️,
              humidité 78%, vent 18 km/h]"
    """
    return (
        f"[Météo actuelle à {weather['city']} : "
        f"{weather['temperature']}°C "
        f"(ressenti {weather['feels_like']}°C), "
        f"{weather['description']} {weather['icon']}, "
        f"humidité {weather['humidity']}%, "
        f"vent {weather['wind_speed']} km/h]"
    )


def format_weather_for_discord(weather: dict) -> str:
    """
    Formate les données météo pour un affichage riche sur Discord.

    Utilisé par la commande !meteo de bot.py.
    Le format Markdown Discord permet titres, gras et emojis.

    :param weather: Dictionnaire retourné par get_weather().
    :return: Message multiligne formaté pour Discord, avec emojis et gras.
    """
    return (
        f"## {weather['icon']} Météo à {weather['city']}\n"
        f"🌡️ **Température** : {weather['temperature']}°C "
        f"(ressenti {weather['feels_like']}°C)\n"
        f"🌤️ **Conditions** : {weather['description'].capitalize()}\n"
        f"💧 **Humidité** : {weather['humidity']}%\n"
        f"💨 **Vent** : {weather['wind_speed']} km/h"
    )


# DÉTECTION DE VILLE DANS UN MESSAGE

def detect_cities_in_message(message: str) -> list[str]:
    """
    Cherche TOUTES les villes supportées dans un message et les retourne en liste.
 
    Utilise des frontières de mots (\\b) pour éviter les faux positifs :
    "lyonnais" ne déclenchera pas "lyon", "magnifique" ne déclenchera pas "nice".
 
    L'ordre retourné correspond à l'ordre d'apparition des villes dans le texte,
    ce qui permet à bot.py d'injecter les contextes dans le bon ordre.
 
    Exemples :
        detect_cities_in_message("Comparer Lyon et Bordeaux")  → ["lyon", "bordeaux"]
        detect_cities_in_message("Que faire à Strasbourg ?")   → ["strasbourg"]
        detect_cities_in_message("Un plat lyonnais typique")   → []
        detect_cities_in_message("Bonjour !")                  → []
 
    :param message: Le texte brut du message Discord.
    :return: Liste des noms de villes en minuscules trouvées dans le message.
             Liste vide si aucune ville n'est détectée.
    """
    message_lower = message.lower()
    found = []
 
    for city in CITY_NAME_MAP:
        if re.search(r'\b' + city + r'\b', message_lower):
            found.append(city)
 
    return found

def detect_city_in_message(message: str) -> str | None:
    """
    Cherche si un message contient le nom d'une ville supportée.

    Utilise une expression régulière avec frontières de mots (\\b) pour éviter
    les faux positifs. Sans regex, "nice" était détecté dans "magnifique"
    et "lyon" dans "lyonnais".

    Exemples :
        detect_city_in_message("Que faire à Lyon ?")     → "lyon"
        detect_city_in_message("Il pleut à BORDEAUX")    → "bordeaux"
        detect_city_in_message("Un plat lyonnais")       → None  ✅ corrigé
        detect_city_in_message("C'est magnifique ici")   → None  ✅ corrigé
        detect_city_in_message("Bonjour !")               → None

    :param message: Le texte brut du message Discord.
    :return: Le nom de la ville en minuscules si trouvée ("lyon", "paris"...),
             None sinon.
    """
    message_lower = message.lower()

    for city in CITY_NAME_MAP:
        if re.search(r'\b' + city + r'\b', message_lower):
            return city

    return None


# FONCTION PRIVÉE : sélection de l'emoji météo

def _get_weather_icon(description: str) -> str:
    """
    Retourne un emoji météo correspondant à une description anglaise brute.

    Fonction privée (préfixe _) : usage interne uniquement, appelée
    par get_weather() pour enrichir le dictionnaire retourné.

    :param description: Description anglaise brute retournée par l'API OpenWeatherMap.
                        Exemples : "light rain", "clear sky", "overcast clouds"
    :return: Emoji Unicode correspondant. "🌡️" par défaut si inconnu.
    """
    icons = {
        "clear sky":            "☀️",
        "few clouds":           "🌤️",
        "scattered clouds":     "⛅",
        "broken clouds":        "🌥️",
        "overcast clouds":      "☁️",
        "shower rain":          "🌦️",
        "drizzle":              "🌦️",
        "rain":                 "🌧️",
        "light rain":           "🌧️",
        "moderate rain":        "🌧️",
        "heavy intensity rain": "⛈️",
        "thunderstorm":         "⛈️",
        "snow":                 "❄️",
        "light snow":           "🌨️",
        "mist":                 "🌫️",
        "fog":                  "🌫️",
        "haze":                 "🌫️",
    }
    return icons.get(description, "🌡️")


# BLOC DE TEST AUTONOME

if __name__ == "__main__":
    print("=== Test du module weather.py ===\n")

    print("Test 1 — Ville valide (Lyon) :")
    weather = get_weather("Lyon")
    if weather:
        print(f"  Données brutes  : {weather}")
        print(f"  Format Mistral  : {format_weather_for_mistral(weather)}")
        print(f"  Format Discord  :\n{format_weather_for_discord(weather)}")
    else:
        print("  ❌ Échec — vérifie ta WEATHER_API_KEY dans .env")

    print()

    print("Test 2 — Ville non supportée (Rennes) :")
    if get_weather("Rennes") is None:
        print("  ✅ Retourne bien None pour une ville non supportée")

    print()

    print("Test 3 — Détection avec regex :")
    cas = [
        ("Que faire à Bordeaux ce week-end ?", "bordeaux"),
        ("Donne-moi des idées à STRASBOURG",   "strasbourg"),
        ("Un plat lyonnais typique",            None),       # faux positif corrigé
        ("C'est magnifique ici",                None),       # "nice" dans "magnifique" corrigé
        ("Bonjour !",                           None),
    ]
    for msg, attendu in cas:
        resultat = detect_city_in_message(msg)
        statut = "✅" if resultat == attendu else "❌"
        print(f"  {statut} \"{msg}\" → {resultat} (attendu : {attendu})")