# datatourisme_client.py — Récupération de POIs via l'API DATAtourisme

# Ce fichier a UNE seule responsabilité :
# interroger l'API DATAtourisme pour récupérer des Points d'Intérêt (POIs)
# autour d'une ville, et formater ces données pour les injecter dans
# le contexte de Mistral ou les afficher directement sur Discord.

# POURQUOI DATAtourisme ?
# Mistral connaît les grandes attractions, mais ses données s'arrêtent
# à sa date d'entraînement. DATAtourisme fournit des données officielles
# et à jour : musées, monuments, activités, événements...
# En les injectant dans le prompt, Mistral peut citer de vraies adresses.

# FLUX DE CE MODULE :

#   bot.py détecte "Bordeaux" dans le message
#        │
#        ▼
#   get_pois("bordeaux") → [
#     {"name": "Cité du Vin", "type": "Musée", "description": "..."},
#     {"name": "Place de la Bourse", "type": "Monument", ...},
#   ]
#        │
#        ▼
#   format_pois_for_mistral(pois, "Bordeaux")
#     → "[POIs à Bordeaux : Cité du Vin (Musée), Place de la Bourse (Monument)]"
#        │
#        ▼
#   Injecté dans le system_prompt → Mistral cite de vraies adresses


import requests
import os
import logging
from dotenv import load_dotenv

load_dotenv()

# Logger du module
logger = logging.getLogger(__name__)

DATATOURISME_API_KEY = os.getenv("DATATOURISME_API_KEY")

if not DATATOURISME_API_KEY:
    logger.warning("DATATOURISME_API_KEY est absente du .env — les appels DATAtourisme échoueront.")

DATATOURISME_API_URL = "https://api.datatourisme.fr/v1/catalog"

logger.debug("DATATOURISME_API_URL = %s ", DATATOURISME_API_URL)

CITY_COORDS = {
    "paris":       (48.8566,  2.3522,  8),
    "marseille":   (43.2965,  5.3698,  6),
    "lyon":        (45.7640,  4.8357,  5),
    "toulouse":    (43.6047,  1.4442,  5),
    "nice":        (43.7102,  7.2620,  4),
    "nantes":      (47.2184, -1.5536,  5),
    "montpellier": (43.6108,  3.8767,  5),
    "strasbourg":  (48.5734,  7.7521,  8),
    "bordeaux":    (44.8378, -0.5792,  5),
    "lille":       (50.6292,  3.0573,  5),
}

POI_TYPE_TRANSLATIONS = {
    "Museum":                   "Musée",
    "CulturalSite":             "Site culturel",
    "RemarkableBuilding":       "Bâtiment remarquable",
    "Church":                   "Église",
    "Castle":                   "Château",
    "Park":                     "Parc",
    "NaturalHeritage":          "Patrimoine naturel",
    "SportsAndLeisurePlaces":   "Loisirs / Sports",
    "EntertainmentAndEvent":    "Événement",
    "Restaurant":               "Restaurant",
    "Accommodation":            "Hébergement",
    "TouristInformationCenter": "Office de tourisme",
    "LocalTouristOffice":       "Office de tourisme",
    "PlaceOfInterest":          "Lieu d'intérêt",
}


# FONCTION PRIVÉE : extraction du type de POI

def _extract_poi_type(rdf_types: list) -> str:
    """
    Traduit le type d'un POI depuis sa liste de types retournés par l'API.

    L'API v1 retourne des strings directes (pas des URIs) comme :
    ["PointOfInterest", "CulturalSite", "PlaceOfInterest"]
    On parcourt la liste et on retourne la première traduction trouvée
    qui n'est pas le type générique "PointOfInterest".

    :param rdf_types: Liste de strings représentant les types du POI.
    :return: La traduction française du premier type spécifique trouvé,
             ou "Lieu d'intérêt" si aucun type connu n'est trouvé.
    """
    for type_str in rdf_types:
        if type_str == "PointOfInterest":
            continue
        if type_str in POI_TYPE_TRANSLATIONS:
            return POI_TYPE_TRANSLATIONS[type_str]

    return "Lieu d'intérêt"


# FONCTION PRINCIPALE : get_pois

def get_pois(city_name: str, limit: int = 5) -> list | None:
    """
    Récupère des Points d'Intérêt (POIs) pour une ville via l'API DATAtourisme.

    Utilise l'API REST v1 avec filtre par nom de commune (addressLocality).
    Retourne une liste de dictionnaires prêts à être formatés.

    :param city_name: Nom de la ville (insensible à la casse).
                      Doit correspondre à une ville de CITY_COORDS.
    :param limit:     Nombre maximum de POIs à retourner. Défaut : 5.
    :return: Liste de dicts avec les clés "name", "type", "description".
             Liste vide si l'API répond mais ne trouve rien.
             None si la ville n'est pas supportée ou si l'API est inaccessible.
    """
    city_key = city_name.lower().strip()

    if city_key not in CITY_COORDS:
        logger.warning("Ville non supportée par DATAtourisme : %s", city_name)
        return None

    city_display = city_key.title()

    params = {
        "filters": f"isLocatedAt.address.addressLocality[eq]={city_display}",
        "limit":   limit,
    }

    headers = {
        "X-API-Key": DATATOURISME_API_KEY,
        "Accept":    "application/json",
    }

    try:
        response = requests.get(
            DATATOURISME_API_URL,
            params=params,
            headers=headers,
            timeout=10,
        )

        response.raise_for_status()
        data = response.json()
        objects = data.get("objects", [])

        if not objects:
            logger.info("Aucun POI trouvé pour %s", city_display)
            return []

        pois = []

        for obj in objects:
            label = obj.get("label", {})
            name = label.get("@fr") or label.get("@en") or "Nom inconnu"

            rdf_types = obj.get("type", [])
            if isinstance(rdf_types, str):
                rdf_types = [rdf_types]
            poi_type = _extract_poi_type(rdf_types)

            description = ""
            has_desc = obj.get("hasDescription", [])
            if has_desc:
                short = has_desc[0].get("shortDescription", {})
                description = short.get("@fr") or short.get("@en") or ""

            if name != "Nom inconnu":
                pois.append({
                    "name":        name,
                    "type":        poi_type,
                    "description": description,
                })

        logger.info("%d POIs récupérés pour %s", len(pois), city_display)
        return pois

    except requests.exceptions.Timeout:
        logger.warning("Timeout lors de la récupération des POIs pour %s", city_name)
        return None
    except requests.exceptions.HTTPError as e:
        logger.error("Erreur HTTP DATAtourisme pour %s : %s", city_name, e)
        return None
    except requests.exceptions.ConnectionError:
        logger.error("Impossible de joindre l'API DATAtourisme (connexion)")
        return None
    except Exception as e:
        logger.error("Erreur inattendue DATAtourisme pour %s : %s", city_name, e)
        return None


# FORMATAGE POUR MISTRAL

def format_pois_for_mistral(pois: list, city_name: str) -> str:
    """
    Formate une liste de POIs en une phrase courte pour injection dans le prompt.

    Le format entre crochets est cohérent avec format_weather_for_mistral() :
    compact, factuel, encadré pour signaler à Mistral que c'est une donnée
    contextuelle externe (pas une instruction de comportement).

    :param pois:      Liste de dicts retournée par get_pois().
    :param city_name: Nom de la ville pour personnaliser le message.
    :return: Chaîne formatée, ex :
             "[POIs à Lyon : Musée des Beaux-Arts (Musée) · Parc de la Tête d'Or (Parc)]"
             Chaîne vide si pois est vide.
    """
    if not pois:
        return ""

    poi_labels = [f"{poi['name']} ({poi['type']})" for poi in pois]
    pois_text = " · ".join(poi_labels)
    city_display = city_name.title()

    return f"[POIs à {city_display} : {pois_text}]"


def format_pois_for_discord(pois: list, city_name: str) -> str:
    """
    Formate une liste de POIs pour un affichage riche sur Discord.

    Utilisé par la commande !pois de bot.py.
    Le format Markdown Discord permet titres, gras, italique et emojis.
    Les descriptions sont tronquées à 150 caractères pour rester lisibles.

    :param pois:      Liste de dicts retournée par get_pois().
    :param city_name: Nom de la ville pour le titre du message.
    :return: Message multiligne formaté pour Discord avec numérotation
             et descriptions courtes. Message d'absence si pois est vide.
    """
    if not pois:
        return f"Aucun point d'intérêt trouvé pour {city_name.title()}."

    lines = [f"## 🗺️ Points d'intérêt à {city_name.title()}\n"]

    for i, poi in enumerate(pois, start=1):
        lines.append(f"**{i}. {poi['name']}** _{poi['type']}_")

        if poi.get("description"):
            desc = poi["description"][:150]
            if len(poi["description"]) > 150:
                desc += "..."
            lines.append(f"   {desc}")

        lines.append("")

    return "\n".join(lines)


# BLOC DE TEST AUTONOME

if __name__ == "__main__":
    logging.basicConfig(
        level=logging.DEBUG,
        format="%(asctime)s [%(levelname)-8s] %(name)s — %(message)s",
        datefmt="%H:%M:%S",
    )
 
    print("=== Test du module datatourisme_client.py ===\n")
 
    print("Test 1 — Ville valide (Lyon) :")
    pois = get_pois("Lyon", limit=5)
    if pois is None:
        print("  ❌ Échec — vérifie ta DATATOURISME_API_KEY dans .env")
    elif len(pois) == 0:
        print("  ⚠️ Aucun POI retourné — l'API fonctionne mais pas de résultat")
    else:
        print(f"  ✅ {len(pois)} POIs récupérés")
        print(f"  Format Mistral  : {format_pois_for_mistral(pois, 'Lyon')}")
        print(f"  Format Discord  :\n{format_pois_for_discord(pois, 'Lyon')}")
 
    print()
 
    print("Test 2 — Ville non supportée (Rennes) :")
    if get_pois("Rennes") is None:
        print("  ✅ Retourne bien None pour une ville non supportée")
 
    print()
 
    print("Test 3 — Liste vide :")
    if format_pois_for_mistral([], "Lyon") == "":
        print("  ✅ Retourne bien '' pour une liste vide")