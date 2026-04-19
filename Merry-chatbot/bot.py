# bot.py — Point d'entrée principal du bot Discord MERRY

## Ce fichier orchestre l'ensemble du bot :
#   1. Configuration centralisée du logging (item 9)
#   2. Connexion à Discord
#   3. Health check Ollama au démarrage (item 10)
#   4. Écoute des commandes (!merry, !meteo, !pois, !reset, !aide, !bonjour)
#   5. Gestion de la mémoire conversationnelle par salon (item 1)
#   6. Support multi-villes : météo + POIs injectés pour chaque ville
#      détectée dans le message (item 8)
#   7. Réinjection du contexte de la dernière ville si le message courant
#      ne contient pas de ville explicite (fix hallucination)
#
# FLUX D'UNE COMMANDE !merry avec plusieurs villes (item 8) :
#
#   Utilisateur : "!merry Comparer Lyon et Bordeaux pour un week-end"
#        │
#        ▼
#   detect_cities_in_message() → ["lyon", "bordeaux"]
#        │
#        ├──► get_weather("lyon")     + get_pois("lyon")
#        └──► get_weather("bordeaux") + get_pois("bordeaux")
#        │
#        ▼
#   system_prompt enrichi :
#     [Météo à Lyon : ...]   [Météo à Bordeaux : ...]
#     [POIs à Lyon : ...]    [POIs à Bordeaux : ...]
#        │
#        ▼
#   Mistral répond avec un contexte réel pour les deux villes
#
import discord
from discord.ext import commands
from collections import defaultdict
import logging
import os
import requests
from dotenv import load_dotenv
from ollama_client import ask_mistral_with_history
from weather import (
    get_weather,
    format_weather_for_mistral,
    format_weather_for_discord,
    detect_cities_in_message,
    detect_city_in_message,
    CITY_NAME_MAP,
)
from datatourisme_client import get_pois, format_pois_for_mistral, format_pois_for_discord

load_dotenv()

# CONFIGURATION DU LOGGING 
# Niveaux utilisés dans ce projet :
#   DEBUG   → détails techniques (payloads, villes extraites...)
#   INFO    → événements normaux (bot connecté, POIs récupérés...)
#   WARNING → situation anormale mais non bloquante (ville non trouvée...)
#   ERROR   → erreur qui empêche une fonctionnalité de marcher
logging.basicConfig(
    level=logging.INFO,                              # Niveau minimum affiché
    format="%(asctime)s [%(levelname)-8s] %(name)s — %(message)s",
    datefmt="%H:%M:%S",
)

logger = logging.getLogger(__name__)

# CHARGEMENT DE LA CONFIGURATION
DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")

if not DISCORD_TOKEN:
    raise ValueError(
        "[ERREUR] DISCORD_TOKEN est absent ou vide.\n"
        "Vérifie que ton fichier .env contient bien : DISCORD_TOKEN=ton_token_ici"
    )

SYSTEM_PROMPT_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "system_prompt.txt"
)

with open(SYSTEM_PROMPT_PATH, "r", encoding="utf-8") as f:
    BASE_SYSTEM_PROMPT = f.read()

logger.info("System prompt chargé (%d caractères)", len(BASE_SYSTEM_PROMPT))

# HISTORIQUE CONVERSATIONNEL
conversation_history: dict[int, list[dict]] = defaultdict(list)
MAX_HISTORY_MESSAGES = 20

# CONFIGURATION DISCORD
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)


# FONCTION UTILITAIRE : _extract_last_city_from_history

def _extract_last_city_from_history(history: list[dict]) -> str | None:
    """
    Parcourt l'historique du salon à rebours pour trouver la dernière ville
    mentionnée dans les messages de l'utilisateur.

    Utilisée quand le message courant ne contient pas de ville explicite
    ("et pour manger ?"). On récupère la dernière ville connue pour réinjecter
    la météo et les POIs correspondants, évitant ainsi que Mistral hallucine
    une ville par défaut.

    Exemple :
        historique = [
            {"role": "user",      "content": "Que faire à Strasbourg ?"},
            {"role": "assistant", "content": "Je te conseille la Petite France..."},
            {"role": "user",      "content": "et pour un restaurant haut de gamme ?"}
        ]
        → retourne "strasbourg"

    :param history: Liste des messages du salon au format Ollama.
    :return: Nom de la ville en minuscules si trouvée, None sinon.
    """
    for msg in reversed(history):
        if msg["role"] == "user":
            city = detect_city_in_message(msg["content"])
            if city:
                logger.debug("Ville extraite de l'historique : %s", city)
                return city

    return None


# FONCTION UTILITAIRE : _build_context_for_cities

def _build_context_for_cities(cities: list[str]) -> str:
    """
    Construit le bloc de contexte (météo + POIs) pour une liste de villes.

    Appelée par la commande !merry pour enrichir le system prompt avec les
    données réelles de chaque ville détectée dans le message de l'utilisateur.
    Supporte une ou plusieurs villes (item 8).

    Exemple avec deux villes :
        cities = ["lyon", "bordeaux"]
        →
        "[Météo actuelle à Lyon : 14°C, nuageux ☁️, humidité 72%, vent 12 km/h]
         [Météo actuelle à Bordeaux : 18°C, ciel dégagé ☀️, humidité 55%, vent 8 km/h]
         [POIs à Lyon : Musée des Beaux-Arts (Musée) · Parc de la Tête d'Or (Parc)]
         [POIs à Bordeaux : Cité du Vin (Musée) · Place de la Bourse (Monument)]"

    :param cities: Liste de noms de villes en minuscules (ex: ["lyon", "bordeaux"]).
    :return: Chaîne de contexte prête à être injectée dans le system prompt.
             Chaîne vide si aucune ville ou si toutes les API échouent.
    """
    context_lines = []

    for city in cities:
        weather_data = get_weather(city)
        if weather_data:
            line = format_weather_for_mistral(weather_data)
            context_lines.append(line)
            logger.info("Météo injectée pour %s : %s", city, line)
        else:
            logger.warning("Météo indisponible pour %s", city)

        pois = get_pois(city, limit=5)
        if pois:
            line = format_pois_for_mistral(pois, city)
            context_lines.append(line)
            logger.info("POIs injectés pour %s : %s", city, line)
        else:
            logger.warning("POIs indisponibles pour %s", city)

    return "\n".join(context_lines)


# ÉVÉNEMENT : on_ready

@bot.event
async def on_ready():
    """
    Événement déclenché une seule fois quand le bot est connecté et prêt.

    Affiche les informations de connexion et effectue un health check
    sur Ollama pour prévenir dès le démarrage si le LLM est inaccessible (item 10).
    """
    logger.info("✅ %s est connecté et prêt !", bot.user)
    logger.info("Présent dans %d serveur(s)", len(bot.guilds))

    _check_ollama_health()


def _check_ollama_health():
    """
    Vérifie qu'Ollama est accessible sur http://localhost:11434.

    Effectue un GET léger sur la racine du serveur Ollama.
    Ne lève aucune exception : en cas d'échec, logue un WARNING et retourne.
    Appelée dans on_ready() pour un diagnostic immédiat au démarrage.

    :return: True si Ollama répond, False sinon.
    """
    try:
        response = requests.get("http://localhost:11434", timeout=2)
        if response.status_code == 200:
            logger.info("✅ Ollama est accessible (modèle : mistral)")
            return True
        else:
            logger.warning(
                "⚠️ Ollama répond mais avec le statut HTTP %d", response.status_code
            )
            return False

    except requests.exceptions.ConnectionError:
        logger.warning(
            "⚠️ Ollama est INACCESSIBLE — lance-le avec : ollama serve\n"
            "    Les commandes !merry ne fonctionneront pas."
        )
        return False

    except requests.exceptions.Timeout:
        logger.warning(
            "⚠️ Ollama ne répond pas (timeout 2s) — vérifie qu'il est bien lancé."
        )
        return False


# COMMANDE : !bonjour

@bot.command(name="bonjour")
async def bonjour(ctx: commands.Context):
    """
    Commande !bonjour — Répond avec un message d'accueil personnalisé.

    :param ctx: Contexte Discord fourni automatiquement par discord.py.
    """
    username = ctx.author.display_name
    await ctx.send(
        f"Bonjour **{username}** ! 👋 Je suis **MERRY**, ton guide touristique. "
        f"Tape `!aide` pour découvrir ce que je sais faire !"
    )


# COMMANDE : !aide

@bot.command(name="aide")
async def aide(ctx: commands.Context):
    """
    Commande !aide — Affiche la liste complète des commandes disponibles.

    :param ctx: Contexte Discord fourni automatiquement par discord.py.
    """
    message_aide = (
        "## 🗺️ MERRY — Guide Touristique IA\n\n"
        "**Commandes disponibles :**\n"
        "`!merry <question>` — Pose-moi une question sur une ou plusieurs villes\n"
        "`!meteo <ville>` — Météo actuelle d'une ville\n"
        "`!pois <ville>` — Points d'intérêt d'une ville\n"
        "`!reset` — Efface l'historique de conversation de ce salon\n"
        "`!bonjour` — Dis bonjour\n"
        "`!aide` — Affiche ce message\n\n"
        "**Villes couvertes :**\n"
        "Paris · Marseille · Lyon · Toulouse · Nice\n"
        "Nantes · Montpellier · Strasbourg · Bordeaux · Lille\n\n"
        "**Exemples :**\n"
        "`!merry Que faire à Lyon ce week-end ?`\n"
        "`!merry Comparer Paris et Bordeaux pour un city trip`\n"
        "`!meteo Bordeaux`\n"
        "`!pois Strasbourg`"
    )
    await ctx.send(message_aide)


# COMMANDE : !meteo

@bot.command(name="meteo")
@commands.cooldown(1, 10, commands.BucketType.user)
async def meteo(ctx: commands.Context, *, ville: str):
    """
    Commande !meteo <ville> — Affiche la météo actuelle d'une ville française.

    :param ctx:   Contexte Discord fourni automatiquement par discord.py.
    :param ville: Nom de la ville saisi après !meteo.
    """
    async with ctx.typing():
        weather_data = get_weather(ville.strip())

        if weather_data is None:
            await ctx.send(
                f"⚠️ Je n'ai pas pu récupérer la météo pour **{ville.strip()}**.\n"
                f"Villes disponibles : Paris, Marseille, Lyon, Toulouse, Nice, "
                f"Nantes, Montpellier, Strasbourg, Bordeaux, Lille."
            )
            return

        await ctx.send(format_weather_for_discord(weather_data))


# COMMANDE : !pois

@bot.command(name="pois")
@commands.cooldown(1, 15, commands.BucketType.user)
async def pois(ctx: commands.Context, *, ville: str):
    """
    Commande !pois <ville> — Affiche les points d'intérêt d'une ville française.

    :param ctx:   Contexte Discord fourni automatiquement par discord.py.
    :param ville: Nom de la ville saisi après !pois.
    """
    async with ctx.typing():
        pois_data = get_pois(ville.strip(), limit=5)

        if pois_data is None:
            await ctx.send(
                f"⚠️ Ville non reconnue : **{ville.strip()}**.\n"
                f"Villes disponibles : Paris, Marseille, Lyon, Toulouse, Nice, "
                f"Nantes, Montpellier, Strasbourg, Bordeaux, Lille."
            )
            return

        if len(pois_data) == 0:
            await ctx.send(
                f"😕 Aucun point d'intérêt trouvé pour **{ville.strip()}** "
                f"pour le moment. Réessaie plus tard !"
            )
            return

        message = format_pois_for_discord(pois_data, ville.strip())

        if len(message) > 2000:
            for i in range(0, len(message), 2000):
                await ctx.send(message[i:i + 2000])
        else:
            await ctx.send(message)


# COMMANDE : !reset

@bot.command(name="reset")
async def reset(ctx: commands.Context):
    """
    Commande !reset — Efface l'historique de conversation du salon actuel.

    :param ctx: Contexte Discord fourni automatiquement par discord.py.
    """
    channel_id = ctx.channel.id

    if conversation_history[channel_id]:
        nb_messages = len(conversation_history[channel_id])
        conversation_history[channel_id].clear()
        logger.info("Historique effacé pour le salon %d (%d messages)", channel_id, nb_messages)
        await ctx.send(
            "🔄 Historique de conversation effacé ! "
            "Je repars de zéro pour ce salon. Comment puis-je t'aider ?"
        )
    else:
        await ctx.send("ℹ️ Il n'y avait pas d'historique à effacer pour ce salon.")


# COMMANDE : !merry

@bot.command(name="merry")
@commands.cooldown(1, 10, commands.BucketType.user)
async def merry(ctx: commands.Context, *, message: str):
    """
    Commande principale !merry <question> — Guide touristique IA avec mémoire.

    Flux complet pour chaque appel :
      1. Détecte TOUTES les villes dans le message courant (item 8)
      2. Si aucune ville, cherche la dernière dans l'historique
      3. Récupère météo + POIs pour chaque ville identifiée (item 8)
      4. Construit le system prompt enrichi avec tous les contextes
      5. Ajoute le message à l'historique, tronque si nécessaire (items 1, 5)
      6. Envoie l'historique complet à Mistral
      7. Ajoute la réponse à l'historique et l'envoie sur Discord

    :param ctx:     Contexte Discord fourni automatiquement par discord.py.
    :param message: Tout ce qui suit "!merry".
    """
    async with ctx.typing():

        username   = ctx.author.display_name
        channel_id = ctx.channel.id

        # Étape 1 : Détection de TOUTES les villes dans le message
        cities = detect_cities_in_message(message)
        logger.debug("Villes détectées dans le message : %s", cities)

        # Étape 2 : Fallback sur la dernière ville de l'historique
        if not cities and conversation_history[channel_id]:
            last_city = _extract_last_city_from_history(conversation_history[channel_id])
            if last_city:
                cities = [last_city]
                logger.info("Aucune ville dans le message — fallback sur : %s", last_city)

        # Étape 3 : Construction du contexte météo + POIs pour toutes les villes
        context_block = _build_context_for_cities(cities)

        # Étape 4 : Construction du system prompt enrichi
        system_prompt = BASE_SYSTEM_PROMPT + f"\nTu parles actuellement avec : {username}."

        if context_block:
            enriched_system = system_prompt + "\n\n" + context_block
        else:
            enriched_system = system_prompt

        # Étape 5a : Ajout du message courant à l'historique
        conversation_history[channel_id].append({
            "role":    "user",
            "content": message
        })

        # Étape 5b : Troncature de l'historique
        history = conversation_history[channel_id]
        if len(history) > MAX_HISTORY_MESSAGES:
            conversation_history[channel_id] = history[-MAX_HISTORY_MESSAGES:]

        # Étape 6 : Appel à Mistral avec l'historique complet
        response = ask_mistral_with_history(
            messages=conversation_history[channel_id],
            system_prompt=enriched_system
        )

        # Étape 7a : Stockage de la réponse dans l'historique
        conversation_history[channel_id].append({
            "role":    "assistant",
            "content": response
        })

        logger.info(
            "Réponse générée pour %s (salon %d) — %d caractères",
            username, channel_id, len(response)
        )

        # Étape 7b : Envoi sur Discord
        if len(response) > 2000:
            for i in range(0, len(response), 2000):
                await ctx.send(response[i:i + 2000])
        else:
            await ctx.send(response)


# GESTIONNAIRE D'ERREURS GLOBAL

@bot.event
async def on_command_error(ctx: commands.Context, error: commands.CommandError):
    """
    Gestionnaire centralisé pour toutes les erreurs de commandes Discord.

    :param ctx:   Contexte Discord de la commande qui a échoué.
    :param error: Exception levée par discord.py.
    """
    if isinstance(error, commands.MissingRequiredArgument):
        await ctx.send(
            "⚠️ Il manque un argument ! Exemples :\n"
            "`!merry Que faire à Paris ce week-end ?`\n"
            "`!meteo Lyon`\n"
            "`!pois Bordeaux`"
        )

    elif isinstance(error, commands.CommandOnCooldown):
        secondes = round(error.retry_after)
        await ctx.send(
            f"⏳ Doucement ! Réessaie dans **{secondes} seconde(s)**."
        )

    elif isinstance(error, commands.CommandNotFound):
        pass  # Commande inconnue → silence

    else:
        logger.error("Erreur sur la commande %s : %s", ctx.command, error)
        await ctx.send(
            "❌ Une erreur inattendue s'est produite. "
            "Consulte le terminal pour plus de détails."
        )


# LANCEMENT DU BOT

bot.run(DISCORD_TOKEN)