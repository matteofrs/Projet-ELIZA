# 🌍✨ MerryAI — Intelligent Travel Guide Bot  

<p align="center">
  🤖 <strong>Un assistant touristique intelligent sur Discord</strong><br/>
  🧠 Propulsé par IA + données temps réel<br/>
  🇫🇷 Spécialisé dans les grandes villes françaises
</p>

<p align="center">
  <img src="https://img.shields.io/badge/AI-Mistral-blue?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Platform-Discord-5865F2?style=for-the-badge&logo=discord"/>
  <img src="https://img.shields.io/badge/API-OpenWeatherMap-orange?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/API-DATAtourisme-green?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Frontend-Next.js-black?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Status-Production--ready-success?style=for-the-badge"/>
</p>

---

## 🧠 Concept

**MerryAI** est un chatbot intelligent intégré à Discord, spécialisé dans les recommandations touristiques personnalisées.

👉 Il simplifie la découverte de lieux, d’activités, de restaurants et d’événements grâce à l’IA.  
👉 Objectif : **rendre le tourisme plus accessible, rapide et intelligent**. 

---

## ⚡ Features

### 🤖 Intelligence conversationnelle
- Mémoire par salon  
- Compréhension du contexte utilisateur  
- Réponses naturelles et engageantes  

### 🌍 Données en temps réel
- 🌤️ Météo dynamique (OpenWeatherMap)  
- 📍 Points d’intérêt (DATAtourisme)  
- 🔗 Injection intelligente dans le prompt (RAG léger)  

### 🧩 Expérience avancée
- Détection automatique des villes  
- Support multi-villes  
- Réponses personnalisées selon :
  - météo  
  - moment  
  - intention utilisateur  

---

## 🎮 Commandes

```bash
!merry Que faire à Lyon ce week-end ?
!meteo Paris
!pois Bordeaux
!reset
!aide
```

---

## 🎨 Identité visuelle

MerryAI adopte une identité moderne, minimaliste et immersive, combinant **IA, voyage et accessibilité**.  

### 🎨 Palette de couleurs

- Violet : `#A78BFA`  
- Indigo : `#6366F1`  
- Orange (accent) : `#FB923C`  

👉 Utilisation d’un dégradé **violet → indigo** pour les éléments principaux.

### 🔤 Typographie

- Titres : **Inter / Poppins Bold**  
- Texte : **Inter / Poppins Regular / Light**  

### 🎭 Direction artistique

- Style : futuriste léger + startup tech  
- UI :
  - boutons avec gradient  
  - cards arrondies + ombres  
  - badges en glassmorphism  
- Objectif : **expérience intuitive, moderne et engageante**

👉 Charte complète : `docs/charte-graphique.pdf`


---

## 🔥 Exemple réel

```bash
!merry Comparer Lyon et Bordeaux pour un week-end
```

➡️ MerryAI :
- détecte les villes  
- récupère météo + POIs  
- injecte dans le prompt  
- génère une réponse contextualisée  

---

## 🚀 Installation Bot Discord

### 1. Cloner le repo

```bash
git clone git@github.com:EpitechBachelorPromo2028/B-AIA-210-STG-2-1-eliza-4.git
cd Merry-chatbot
```

### 2. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 3. Configurer le fichier `.env`

```env
DISCORD_TOKEN=your_token
WEATHER_API_KEY=your_key
DATATOURISME_API_KEY=your_key
```

---

### 4. Lancer le LLM

```bash
ollama serve
ollama run mistral
```

---

### 5. Lancer le bot

```bash
python bot.py
```

---

## 🌐 Lancer la Landing Page

### 1. Aller dans le dossier frontend

```bash
cd ../my-app
```

### 2. Installer les dépendances

```bash
npm install
```

### 3. Lancer le serveur

```bash
npm run dev
```

### 4. Accès

👉 http://localhost:3000

---

## 🌐 Produit complet

MerryAI est un **produit complet** :

- 🤖 Bot Discord intelligent  
- 🌍 Landing page marketing  
- 🎨 Identité visuelle  
- 📊 Vision business  

---

## 📈 Business Value

✔️ Gain de temps utilisateur  
✔️ Expérience personnalisée  
✔️ Engagement conversationnel  
✔️ Automatisation des recommandations  

---

## ⚖️ Éthique

- Respect de la vie privée  
- Limitation des biais IA  
- Réflexion sur l’effet ELIZA  
- Transparence des recommandations  

---

## 🧪 Stack technique

### Bot
- Python 🐍  
- Discord.py  
- Ollama (Mistral)  

### Landing-page
- Next.js ⚡  
- React  
- Tailwind CSS  

### APIs
- OpenWeatherMap  
- DATAtourisme  

---

## 🎯 Vision

MerryAI représente une nouvelle génération de chatbots :

> 💡 Des assistants utiles, contextualisés et orientés expérience utilisateur.

---

## 👥 Team

Projet réalisé dans le cadre du cursus **Epitech**.


---

<p align="center">
  ✨ <strong>MerryAI — Explore smarter, travel better.</strong> ✨
</p>