# ollama_client.py — Communication avec le LLM Mistral via Ollama

# Ce fichier a UNE seule responsabilité :
# envoyer des messages à Mistral (qui tourne en local via Ollama)
# et retourner sa réponse.

# DEUX FONCTIONS PUBLIQUES :
#   - ask_mistral_with_history() : utilisée par bot.py — envoie un historique
#     complet de conversation pour que Mistral ait du contexte (item 1)
#   - ask_mistral()              : utilisée pour les tests unitaires —
#     envoie un seul message sans historique

# COMMENT FONCTIONNE OLLAMA ?
# Ollama est un serveur local qui expose une API HTTP sur le port 11434.
# On lui envoie une requête POST avec une liste de messages, il retourne
# la réponse de Mistral.


import requests
import os
import logging
from dotenv import load_dotenv

load_dotenv()

logger = logging.getLogger(__name__)

OLLAMA_URL = "http://localhost:11434/api/chat"
OLLAMA_MODEL = "mistral"

PROMPT_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "system_prompt.txt"
)

with open(PROMPT_PATH, "r", encoding="utf-8") as f:
    DEFAULT_SYSTEM_PROMPT = f.read()


# FONCTION INTERNE PARTAGÉE

def _call_ollama(messages: list[dict], system_prompt: str) -> str:
    """
    Envoie une liste de messages à Ollama et retourne la réponse textuelle.

    Fonction interne (préfixe _) partagée par ask_mistral() et
    ask_mistral_with_history(). Centralise la logique d'appel HTTP et
    la gestion d'erreurs pour éviter la duplication de code.

    :param messages:      Liste de messages au format Ollama :
                          [{"role": "user"|"assistant", "content": "..."}]
                          Le message système (role: "system") est ajouté
                          automatiquement en tête de liste dans cette fonction.
    :param system_prompt: Instructions de comportement pour Mistral.
                          Placé en premier dans la liste des messages,
                          avec le role "system".
    :return: Le texte de la réponse de Mistral.
             En cas d'erreur, retourne un message d'erreur lisible
             plutôt que de propager une exception (le bot ne doit pas crasher).
    """
    payload = {
        "model":   OLLAMA_MODEL,
        "stream":  False,
        "messages": [{"role": "system", "content": system_prompt}] + messages
    }

    try:
        response = requests.post(OLLAMA_URL, json=payload, timeout=90)
        response.raise_for_status()
        data = response.json()

        return data["message"]["content"]

    except requests.exceptions.ConnectionError:
        logger.error("Ollama est inaccessible. Lance-le avec : ollama serve")
        return (
            "❌ Je ne peux pas réfléchir en ce moment — "
            "mon cerveau est déconnecté. (Ollama n'est pas lancé)"
        )

    except requests.exceptions.Timeout:
        logger.error("Timeout : Mistral n'a pas répondu en 90 secondes.")
        return (
            "⏳ Je réfléchis encore... "
            "Mistral prend trop de temps à répondre. Réessaie dans un moment."
        )

    except requests.exceptions.HTTPError as e:
        logger.error("Réponse HTTP inattendue d'Ollama : {e}")
        return "❌ Ollama a retourné une erreur. Consulte le terminal."

    except KeyError:
        logger.error("La réponse d'Ollama n'a pas le format attendu.")
        return "❌ La réponse de Mistral était dans un format inattendu."

    except Exception as e:
        logger.error("Erreur inattendue : {e}")
        return "❌ Une erreur inattendue s'est produite. Consulte le terminal."


# FONCTION PRINCIPALE : ask_mistral_with_history 

def ask_mistral_with_history(
    messages: list[dict],
    system_prompt: str = None
) -> str:
    """
    Envoie un historique de conversation complet à Mistral et retourne sa réponse.

    C'est la fonction utilisée par bot.py pour toutes les commandes !merry.
    Passer l'historique complet permet à Mistral de maintenir le contexte
    entre les messages : il "se souvient" des échanges précédents du salon.

    Exemple de ce que `messages` peut contenir :
        [
            {"role": "user",      "content": "Que faire à Lyon ?"},
            {"role": "assistant", "content": "Je te conseille le Vieux-Lyon..."},
            {"role": "user",      "content": "Et pour manger ?"}
        ]
    Mistral lit toute la liste et sait que "pour manger" fait référence à Lyon.

    :param messages:      Liste complète des messages du salon, au format Ollama.
                          Gérée par bot.py via conversation_history[channel_id].
    :param system_prompt: Instructions de comportement pour Mistral.
                          Si None, utilise DEFAULT_SYSTEM_PROMPT.
    :return: La réponse textuelle de Mistral, ou un message d'erreur lisible.
    """
    if system_prompt is None:
        system_prompt = DEFAULT_SYSTEM_PROMPT
        
    logger.debug("Envoi à Ollama — %d messages dans l'historique", len(messages))
    return _call_ollama(messages, system_prompt)


# FONCTION DE COMPATIBILITÉ : ask_mistral

def ask_mistral(user_message: str, system_prompt: str = None) -> str:
    """
    Envoie un message unique à Mistral sans historique et retourne sa réponse.

    Fonction conservée pour les tests directs de ce fichier et pour la
    compatibilité descendante. En production, bot.py utilise
    ask_mistral_with_history() qui gère le contexte conversationnel.

    :param user_message:  Le message unique de l'utilisateur.
    :param system_prompt: Instructions de comportement pour Mistral.
                          Si None, utilise DEFAULT_SYSTEM_PROMPT.
    :return: La réponse textuelle de Mistral, ou un message d'erreur lisible.
    """
    if system_prompt is None:
        system_prompt = DEFAULT_SYSTEM_PROMPT

    return _call_ollama(
        [{"role": "user", "content": user_message}],
        system_prompt
    )


# BLOC DE TEST AUTONOME

if __name__ == "__main__":
    print("=== Test du module ollama_client.py ===\n")
    print("(Assure-toi qu'Ollama est lancé : ollama serve)\n")

    print("Test 1 — Message unique sans historique :")
    reponse = ask_mistral("Que visiter absolument à Strasbourg ?")
    print(f"  Réponse : {reponse}\n")

    print("Test 2 — Conversation avec historique :")
    historique = [
        {"role": "user",      "content": "Que faire à Lyon ?"},
        {"role": "assistant", "content": "Je te conseille le Vieux-Lyon pour commencer."},
        {"role": "user",      "content": "Et pour manger le soir ?"}
    ]
    reponse2 = ask_mistral_with_history(historique)
    print(f"  Réponse : {reponse2}")