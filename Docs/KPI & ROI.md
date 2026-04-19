# PARTIE 1 — KPIs de Merry
 
Les KPIs sont organisés selon les **4 axes imposés par le sujet** :
engagement · fidélité · optimisation des coûts · efficacité dans le temps.
 
---
 
### Axe 1 — Engagement (Acquisition)
 
*Le sujet demande : objectifs d'acquisition et de communication.*  
*Question clé : est-ce que les touristes trouvent Merry et l'utilisent ?*
 
| # | KPI | Définition | Objectif cible | Mode de mesure |
|---|---|---|---|---|
| 1 | **Interactions/jour** | Nombre total de messages échangés avec Merry par jour | **> 50 /jour** | Logs automatiques du bot Discord |
| 2 | **Utilisateurs uniques/semaine** | Nombre de personnes distinctes ayant utilisé Merry sur 7 jours | **> 100 /semaine** | Comptage des ID Discord distincts |
| 3 | **Taux d'activation** | % de nouveaux membres Discord qui parlent à Merry dans les 24h suivant leur arrivée | **> 60 %** | (Nouveaux utilisateurs Merry ÷ Nouveaux membres) × 100 |
| 4 | **Couverture horaire** | % d'interactions se produisant en dehors des heures d'ouverture de l'OT (18h–9h) | **> 40 %** | Filtrage des logs par tranche horaire |
 
---
 
### Axe 2 — Fidélité (Rétention)
 
*Le sujet demande : objectifs de rétention.*  
*Question clé : les touristes reviennent-ils ? L'interaction est-elle qualitative ?*
 
| # | KPI | Définition | Objectif cible | Mode de mesure |
|---|---|---|---|---|
| 5 | **Taux de rétention J+7** | % d'utilisateurs qui reviennent interagir avec Merry 7 jours après leur première utilisation | **> 30 %** | (Utilisateurs actifs J+7 ÷ Utilisateurs J0) × 100 |
| 6 | **Durée moyenne de session** | Temps moyen passé à interagir avec Merry par session | **> 3 minutes** | Timestamps entre premier et dernier message |
| 7 | **Messages moyens par session** | Profondeur de l'interaction — plus c'est élevé, plus l'utilisateur est engagé | **> 5 messages** | Comptage par session dans les logs |
 
---
 
###  Axe 3 — Optimisation des coûts
 
*Le sujet demande : prouver l'impact business sur la chaîne de valeur (cost optimizations).*  
*Question clé : est-ce que Merry fait réellement économiser de l'argent à l'OT ?*
 
| # | KPI | Définition | Objectif cible | Mode de mesure |
|---|---|---|---|---|
| 8 | **Taux de résolution automatique** | % de questions auxquelles Merry répond sans aucune intervention humaine | **> 80 %** | (Questions résolues par Merry ÷ Total questions) × 100 |
| 9 | **Réduction des appels à l'accueil** | Baisse du volume d'appels téléphoniques à l'OT depuis le déploiement de Merry | **− 30 %** | Comparaison registres OT avant/après déploiement |
| 10 | **Coût par interaction** | Coût total de fonctionnement mensuel divisé par le nombre d'interactions | **< 0,05 €** | Coût mensuel ÷ Nombre d'interactions mensuel |
 
---
 
### Axe 4 — Efficacité dans le temps 
 
*Le sujet demande : time efficiency — Merry doit répondre vite et bien.*  
*Question clé : la qualité de service est-elle au rendez-vous ?*
 
| # | KPI | Définition | Objectif cible | Mode de mesure |
|---|---|---|---|---|
| 11 | **Temps de réponse moyen** | Délai entre la question de l'utilisateur et la réponse d'Merry | **< 3 secondes** | Mesure automatique dans le code du bot |
| 12 | **Taux de satisfaction utilisateur** | Note moyenne donnée après chaque échange (système de réaction Discord ) | **> 4 / 5** | Moyenne des notations collectées |
| 13 | **Taux d'abandon** | % d'utilisateurs qui quittent la conversation sans réponse satisfaisante | **< 15 %** | (Sessions sans réponse finale ÷ Total sessions) × 100 |
| 14 | **Disponibilité du service (uptime)** | % du temps où Merry est opérationnel sur l'année | **> 99 %** | Monitoring automatique du bot |
 
---
 
### 📋 Tableau récapitulatif des 14 KPIs
 
| # | KPI | Axe | Objectif |
|---|---|---|---|
| 1 | Interactions/jour | 🟦 Engagement | > 50/jour |
| 2 | Utilisateurs uniques/semaine | 🟦 Engagement | > 100/semaine |
| 3 | Taux d'activation | 🟦 Engagement | > 60 % |
| 4 | Couverture horaire | 🟦 Engagement | > 40 % hors horaires |
| 5 | Taux de rétention J+7 | 🟩 Fidélité | > 30 % |
| 6 | Durée moyenne de session | 🟩 Fidélité | > 3 minutes |
| 7 | Messages moyens/session | 🟩 Fidélité | > 5 messages |
| 8 | Taux de résolution automatique | 🟧 Coûts | > 80 % |
| 9 | Réduction appels OT | 🟧 Coûts | − 30 % |
| 10 | Coût par interaction | 🟧 Coûts | < 0,05 € |
| 11 | Temps de réponse | 🟥 Efficacité | < 3 secondes |
| 12 | Satisfaction utilisateur | 🟥 Efficacité | > 4/5 |
| 13 | Taux d'abandon | 🟥 Efficacité | < 15 % |
| 14 | Disponibilité (uptime) | 🟥 Efficacité | > 99 % |
 
---

# PARTIE 2 — ROI de Merry

Le ROI (Return on Investment) mesure la rentabilité de Merry pour les offices du tourisme.

### Formule 
 
```
ROI = ((Gains générés − Coût de l'investissement) / Coût de l'investissement) × 100
```
 
---

###  Colonne 1 — Les coûts (ce que Merry coûte)
 
| Poste | Coût | Justification |
|---|---|---|
| Développement du bot | **0 €** | Réalisé par l'équipe dans le cadre du projet scolaire |
| Modèle LLM (Mistral 7B via Ollama) | **0 €** | Open source, exécuté en local — aucun coût d'API |
| API OpenWeatherMap | **0 €** | Plan gratuit : 1 000 appels/jour inclus |
| Hébergement Discord | **0 €** | Plateforme gratuite |
| Serveur VPS (option déploiement réel) | **10 €/mois** | Pour hébergement 24h/24 indépendant du PC équipe |
| Maintenance mensuelle | **4h/mois** | Temps humain : mises à jour, monitoring, corrections |
| **TOTAL coût année 1** | **≈ 120 €** | Quasi nul — c'est l'un des atouts majeurs de Merry |
 
> **Pourquoi les coûts sont si bas ?**  
> Merry repose sur une stack 100% open source et locale. Mistral 7B tourne
> directement sur le serveur de l'équipe via Ollama — aucun abonnement OpenAI,
> aucun coût d'API externe. C'est l'un des arguments différenciateurs forts
> face aux solutions concurrentes.
 
---
 
###  Colonne 2 — Les gains (ce que Merry rapporte à l'office de tourisme)
 
#### Gain 1 — Réduction du temps agent à l'accueil
 
```
Hypothèse :
  · 1 agent d'office de tourisme consacre en moyenne 2h/jour à répondre aux questions répétitives
    (horaires, météo, musées, transports, restaurants)
  · Taux horaire moyen d'un agent OT : 15 €/h brut charges comprises
  · Jours d'ouverture annuels : 200 jours
 
Calcul :
  2h × 15 €/h × 200 jours = 6 000 €/an économisés
```
 
**→ Merry libère 2h/jour d'un agent pour des tâches à plus haute valeur ajoutée.**
 
---
 
#### Gain 2 — Évite le recrutement d'un saisonnier
 
```
Hypothèse :
  · une office de tourisme embauche 1 CDD saisonnier 3 mois (juin-août) pour gérer le pic pendant les vacances d'été
  · Salaire brut : 1 500 €/mois
  · Charges patronales : +45 % = 2 175 €/mois réels
 
Calcul :
  2 175 € × 3 mois = 6 525 €/an économisés
```
 
**→ Merry absorberais le surplus de questions des touristes pendant les b sans avoir le besoins d'un recrutement supplémentaire.**
 
---
 
#### Gain 3 — Valeur de la disponibilité 24h/24
 
```
Hypothèse :
  · Merry traite en moyenne 15 questions par nuit (18h–9h)(office de tourisme fermé)
  · Valeur d'une interaction résolue : 0,20 €
    (coût évité d'un appel non décroché + satisfaction touriste préservée)
 
Calcul :
  15 interactions × 0,20 € × 365 jours = 1 095 €/an de valeur ajoutée
```
 
**→ Merry génère de la valeur même quand l'office de tourisme est fermé.**
 
---
 
### Calcul du ROI final
 
| Élément | Montant annuel |
|---|---|
| Gain 1 — Réduction temps agent | 6 000 € |
| Gain 2 — Éviter le recrutement saisonnier | 6 525 € |
| Gain 3 — Disponibilité 24h/24 | 1095 € |
| **Total des gains année 1** | **18 000 €** |
| **Total des coûts année 1** | **120 €** |
 
```
ROI = ((13 620 € − 120 €) / 120 €) × 100
 
ROI = (11 250 / 120) × 100
 
ROI = 9375 %
```
 
> **Lecture du résultat** : Pour chaque euro investi dans Merry, l’office de tourisme en récupère environ 94. Cela signifie que le projet est très largement rentable dès la première année.
> Même en prenant des hypothèses plus prudentes (baisse du nombre d’interactions ou du temps économisé), le ROI resterait largement positif, ce qui confirme la viabilité économique et l’intérêt stratégique de Merry pour un office de tourisme.
 
---