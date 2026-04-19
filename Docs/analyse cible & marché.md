# 📊 Analyse Cible & Marché — Projet Merry
 
> **Projet** :  Chatbot guide touristique sur Discord  
> **Stack** : Mistral 7B (Ollama, local) + Bot Discord Python + API OpenWeatherMap  
> **Cible business** : Offices du tourisme, municipalités (B2B) + Touristes (B2C)
 
---
 
## 🎯 Partie 1 — Analyse de la Cible
 
### Contexte de déploiement
 
faire un tchat chatbot guide touristique conçu pour être déployé sur Discord dans les
principales villes touristiques françaises. Son modèle commercial est **double** : il cible
simultanément les structures institutionnelles (B2B) qui l'adoptent, et les touristes (B2C)
qui l'utilisent.
 
---
 
### 🏛️ Cible B2B — Les institutions touristiques
 
#### Qui sont-ils ?
 
| Type de structure | Rôle | Taille estimée |
|---|---|---|
| Offices du tourisme | Accueil, information, promotion locale | 2 000+ en France |
| Mairies / Municipalités | Politiques touristiques, budget communication | 36 000 communes |
| Régions & Départements | Tourisme territorial, financement | 101 entités |
 
#### Leurs besoins concrets
 
- **Réduire la charge d'accueil** : un agent en office du tourisme répond en moyenne
  aux mêmes 20 questions chaque jour (horaires, musées, restaurants, météo, transports)
- **Assurer une disponibilité 24h/24** : les touristes posent des questions le soir et
  le week-end, quand les offices sont fermés
- **Communiquer en plusieurs langues** : la barrière linguistique est un frein majeur
  pour les touristes étrangers
- **Réduire les coûts opérationnels** : recruter du personnel saisonnier est coûteux
  et complexe
- **Moderniser leur image** : les collectivités cherchent à afficher une image
  innovante et digitale
 
#### Ce que Merry leur apporte
 
- Automatisation des questions fréquentes → **libère du temps humain pour les cas complexes**
- Disponibilité permanente → **zéro interruption de service**
- Déploiement sur Discord → **aucune infrastructure lourde à installer**
- Modèle local (Mistral 7B via Ollama) → **aucune donnée envoyée à des serveurs tiers**
 
---
 
### 🧳 Cible B2C — Les touristes
 
#### Qui sont-ils ?
 
La France est la **destination touristique mondiale n°1** avec **100 millions de visiteurs
étrangers** en 2023. Le profil type des utilisateurs de Merry :
 
| Segment | Caractéristiques | Besoin principal |
|---|---|---|
| Touristes étrangers | Non-francophones, dépaysés | Informations pratiques en leur langue |
| Jeunes voyageurs (18-35 ans) | Natifs du digital, utilisateurs de Discord | Réponses rapides, sans téléphoner |
| Familles en vacances | Planification, logistique | Itinéraires, activités, météo |
| Voyageurs solo | Autonomie, exploration | Recommandations personnalisées |
 
#### Leurs besoins concrets
 
- Obtenir des **informations pratiques immédiatement** (horaires, accès, prix)
- Connaître la **météo locale** pour planifier leur journée
- Découvrir des **lieux incontournables et des adresses locales**
- Ne pas avoir à **chercher sur 5 sites différents**
- Pouvoir poser des questions **dans leur langue maternelle**
 
#### Ce qur le tchat bot leur apporte
 
- Un **interlocuteur disponible à toute heure** sur une plateforme déjà connue (Discord)
- Des **réponses personnalisées** basées sur leur situation (météo en temps réel,
  lieux à proximité)
- Une **expérience fluide** sans téléchargement d'application supplémentaire
 
---
 
### 🏆 Top 10 des villes cibles prioritaires
 
Classement établi selon 3 critères : fréquentation touristique annuelle,
présence d'un office du tourisme actif, potentiel de déploiement digital.
 
| Rang | Ville | Touristes/an | Argument clé pour Merry |
|---|---|---|---|
| 🥇 1 | **Paris** | 44 millions | Volume colossal, touristes étrangers majoritaires, besoin multilingue critique |
| 🥈 2 | **Nice** | 14 millions | Tourisme balnéaire + Carnaval, forte saisonnalité, profil international |
| 🥉 3 | **Versailles** | 10 millions | Château parmi les plus visités au monde, saturation de l'accueil humain |
| 4 | **Marseille** | 8 millions | Porte d'entrée méditerranéenne, diversité culturelle, MuCEM |
| 5 | **Lyon** | 6 millions | 2ème ville touristique, gastronomie, tourisme d'affaires |
| 6 | **Bordeaux** | 6 millions | Tourisme viticole, UNESCO, clientèle internationale premium |
| 7 | **Strasbourg** | 3,5 millions | Marchés de Noël mondialement connus, frontaliers, Parlement européen |
| 8 | **Avignon** | 3 millions | Festival, patrimoine UNESCO, forte saisonnalité estivale |
| 9 | **Annecy** | 3 millions | Tourisme nature 4 saisons, clientèle jeune et connectée |
| 10 | **Mont-Saint-Michel** | 3 millions | Site isolé, questions logistiques très fréquentes (marées, accès, horaires) |
 
 
---
 
## 📈 Partie 2 — Analyse du Marché
 
### 📐 Axe 1 — Taille du marché
 
#### Le tourisme en France : un marché colossal
 
| Indicateur | Chiffre | Source |
|---|---|---|
| Visiteurs étrangers en France | **100 millions** en 2023 | Atout France |
| Recettes touristiques | **63 milliards €** en 2023 | Banque de France |
| Offices du tourisme actifs | **2 000+** en France | Fédération Nationale |
| Emplois dans le tourisme | **2 millions** directs | INSEE |
| Part du PIB français | **7,4 %** | DGE |
 
#### Le marché des chatbots : une explosion mondiale
 
| Indicateur | Chiffre | Source |
|---|---|---|
| Marché mondial des chatbots | **5,4 milliards $** en 2023 | Grand View Research |
| Croissance annuelle prévue (CAGR) | **+23,3 %** jusqu'en 2030 | Grand View Research |
| Marché chatbots en Europe | **1,2 milliard €** en 2024 | Statista |
| Taux d'adoption IA dans le tourisme | **+67 %** entre 2021 et 2023 | Amadeus IT |
 
#### Ce que cela signifie pour Merry
 
>Merry se positionne à l'**intersection de deux marchés en forte croissance** :
> le tourisme français (100M de visiteurs/an) et les solutions IA conversationnelles
> (+23%/an). Le potentiel adressable est immédiat : 2 000 offices du tourisme en France
> représentent autant de clients B2B potentiels.
 
---
 
### ⚔️ Axe 2 — Analyse concurrentielle
 
#### Qui fait déjà quelque chose de similaire ?
 
| Concurrent | Type | Forces | Faiblesses vs Merry |
|---|---|---|---|
| **Guidebot** (startup FR) | Chatbot touristique web | Interface propre, déjà déployé | Pas sur Discord, coût élevé, données cloud |
| **ChatGPT / GPT-4** (OpenAI) | LLM généraliste | Très puissant, multilingue | Données envoyées sur serveurs US, pas de contrôle local, coût API |
| **Google Gemini** | LLM généraliste | Intégré à Google Maps | Pas spécialisé tourisme, pas déployable sur Discord facilement |
| **Visiter.fr / sites OT** | Sites web statiques | Référencement, exhaustivité | Pas interactif, pas disponible 24h/24, pas conversationnel |
| **Alexa / Google Home** | Assistant vocal | Popularité grand public | Pas adapté au tourisme institutionnel, pas Discord |
 
#### Matrice de positionnement
 
```
                    SPÉCIALISÉ TOURISME
                           ▲
                           │
              Guidebot ●   │
                           │
DONNÉES           ─────────┼─────────  DONNÉES
CLOUD                      │              LOCALES
                           │         ● Merry
         ChatGPT ●         │
         Gemini  ●         │
                           │
                           ▼
                    GÉNÉRALISTE
```
 
> **Avantage concurrentiel clé de Merry** : c'est le seul tchatbot touristique qui combine
> **spécialisation locale + données 100% maîtrisées (Mistral local) + déploiement Discord
> + coût de fonctionnement quasi nul**. C'est l'argument différenciateur à marteler
> dans le pitch.
 
---
 
### 📈 Axe 3 — Tendances du marché
 
#### Tendance 1 — L'IA locale et souveraine monte en puissance
 
Depuis 2023, les institutions publiques françaises (mairies, offices du tourisme,
administrations) sont de plus en plus **méfiantes vis-à-vis des LLM américains**
(ChatGPT, Gemini) en raison du RGPD et de la souveraineté des données. Le gouvernement
français pousse activement vers des solutions IA locales et européennes.
 
→ notre tchat bot utiliserait **Mistral 7B via Ollama** : modèle français, exécuté localement,
aucune donnée transmise à l'extérieur. C'est un **argument de vente direct** auprès
des mairies et offices du tourisme.
 
#### Tendance 2 — Discord devient un outil professionnel et institutionnel
 
Discord comptait **150 millions d'utilisateurs actifs mensuels** en 2023. La plateforme,
historiquement associée aux gamers, est désormais massivement utilisée par les communautés
de voyage, les jeunes touristes (18-35 ans) et des institutions culturelles. Plusieurs
musées et villes ont déjà des serveurs Discord actifs.
 

 
#### Tendance 3 — L'automatisation du tourisme s'accélère
 
La pénurie de personnel saisonnier dans le secteur touristique est un problème structurel
en France. Les offices du tourisme cherchent activement des solutions pour **automatiser
les questions répétitives** et recentrer leurs équipes sur des missions à plus haute
valeur ajoutée (conseil personnalisé, événementiel, partenariats).
 

---
 
### 📌 Synthèse — Opportunité marché de Merry
 
| Critère | Évaluation |
|---|---|
| Taille du marché adressable | ✅ Très large (100M touristes, 2 000 OT) |
| Croissance du marché chatbots | ✅ +23%/an jusqu'en 2030 |
| Concurrence directe sur Discord | ✅ Quasi inexistante |
| Alignement avec les tendances | ✅ IA locale, souveraineté, automatisation |
| Barrière à l'entrée pour Merry | ✅ Faible (pas d'infra lourde, stack open source) |
 
> **Conclusion** : notre tchat bot entre sur un marché large, en croissance, avec une concurrence
> directe faible sur son positionnement spécifique (Discord + IA locale + tourisme).
> Les tendances réglementaires (RGPD, souveraineté numérique) et sociales
> (automatisation, Discord) jouent en sa faveur.
 
---
 
