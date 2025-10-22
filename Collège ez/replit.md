# Bot Discord de Modération - School RP (Slash Commands)

## 📌 Aperçu du Projet
Bot Discord de modération complet en Python avec **slash commands (/)**, panel de tickets interactif, système anti-raid, auto-modération et annonces personnalisables. Spécialement conçu pour les serveurs school roleplay avec interface moderne.

## 🏗️ Structure du Projet

```
.
├── main.py                      # Fichier principal du bot
├── cogs/                        # Modules du bot (cogs)
│   ├── __init__.py
│   ├── moderation.py           # Commandes de modération
│   ├── antiraid.py             # Système anti-raid
│   ├── automod.py              # Auto-modération
│   ├── tickets.py              # Système de tickets
│   ├── welcome.py              # Messages de bienvenue/départ
│   └── config_commands.py      # Configuration
├── config.json                 # Configuration (auto-généré)
└── README.md                   # Documentation
```

## 🎯 Fonctionnalités Principales

### 1. Modération Complète
- Commandes: kick, ban, unban, mute, unmute, clear
- Système d'avertissements progressifs avec sanctions automatiques (kick à 3, ban à 5)
- Logs détaillés de toutes les actions

### 2. Anti-Raid Automatique
- Détection de joins massifs (configurable)
- Lockdown automatique du serveur
- Prévention efficace contre les raids

### 3. Auto-Modération
- Filtrage de mots interdits
- Blocage de domaines bannis
- Anti-spam et anti-flood
- Limitation des mentions
- Blocage d'invitations Discord
- Blacklist utilisateurs

### 4. Système de Tickets
- Création avec sujets personnalisés
- Claim/unclaim pour gestion exclusive
- Transcription automatique
- Logs complets

### 5. Annonces Personnalisables
- Messages de bienvenue/départ
- Variables dynamiques: {user}, {server}, {count}

## 🚀 Configuration Initiale

### Prérequis
1. **Token Discord Bot**
   - Créer une application sur [Discord Developer Portal](https://discord.com/developers/applications)
   - Activer les Privileged Gateway Intents (Members, Message Content)
   - Copier le token du bot
   - L'ajouter dans les secrets Replit avec la clé `DISCORD_BOT_TOKEN`

2. **Inviter le bot**
   - Permissions requises: Administrator (ou permissions spécifiques)
   - Générer le lien d'invitation depuis le Developer Portal

### Configuration du Serveur
```bash
# Canaux principaux
!setwelcome #bienvenue
!setgoodbye #au-revoir
!setlog #logs-moderation

# Tickets
!setticketcategory <ID_CATEGORIE>
!setticketlog #logs-tickets

# Modération
!addword mot_interdit
!adddomain site-spam.com
!blacklist @utilisateur
```

## 📋 Commandes Principales (Slash Commands)

### Modération
- `/expulser` - Expulser un membre
- `/bannir` - Bannir un membre
- `/debannir` - Débannir (par ID)
- `/mute` - Mute temporaire
- `/unmute` - Retirer le mute
- `/avertir` - Avertir un membre
- `/avertissements` - Voir les warns
- `/supprimer-avertissements` - Reset warns
- `/nettoyer` - Supprimer messages

### Tickets (Panel avec Boutons)
- `/panel-tickets` - Créer le panel permanent
- **Bouton "Créer un Ticket"** - Les utilisateurs cliquent pour créer
- **Boutons de contrôle** : Prendre en charge, Libérer, Fermer
- `/ajouter-au-ticket` - Ajouter membre (staff)
- `/retirer-du-ticket` - Retirer membre (staff)

### Configuration
- `/config bienvenue` - Canal bienvenue
- `/config logs` - Canal logs
- `/config voir` - Voir config
- `/moderation ajouter-mot` - Mot interdit
- `/moderation blacklist` - Blacklist user

### Aide
- `/aide` - Guide complet des commandes

## 🔧 Paramètres par Défaut

```json
{
  "anti_raid": {
    "enabled": true,
    "max_joins_per_minute": 5,
    "lockdown_duration": 300
  },
  "auto_mod": {
    "spam_threshold": 5,
    "spam_interval": 5,
    "max_mentions": 5,
    "block_invites": true
  },
  "warnings": {
    "warn_threshold_kick": 3,
    "warn_threshold_ban": 5
  }
}
```

## 🛠️ Technologies Utilisées
- **Python 3.11**
- **discord.py 2.6.4** - Bibliothèque Discord
- **asyncio** - Gestion asynchrone
- **JSON** - Stockage configuration

## 📝 Notes de Développement

### Changements Récents (11 Octobre 2025)

#### Version 2.0 - Slash Commands
- ✅ **Migration complète vers slash commands** : Toutes les commandes sont maintenant en `/`
- ✅ **Panel de tickets avec boutons** : Interface moderne avec modal de création
- ✅ **17 slash commands synchronisées** : Auto-complétion et descriptions intégrées
- ✅ **Boutons interactifs** : Prendre en charge, libérer et fermer les tickets via boutons
- ✅ **100% Français** : Toutes les commandes et interfaces en français
- ✅ **Documentation mise à jour** : Guide complet des slash commands (SLASH_COMMANDS.md)

#### Version 1.0 - Base
- ✅ Système de modération complet (kick, ban, mute, warn avec sanctions progressives)
- ✅ Anti-raid avec lockdown automatique (détection joins massifs)
- ✅ Auto-modération avancée (mots interdits, spam, flood, mentions, invites)
- ✅ Système de tickets avec claim/unclaim exclusif et transcription
- ✅ Annonces personnalisables de bienvenue/départ
- ✅ Dashboard de configuration complet
- ✅ Gestion d'erreur pour Privileged Intents avec guide détaillé

### Architecture
Le bot utilise le système de Cogs de discord.py pour organiser les fonctionnalités en modules séparés, facilitant la maintenance et les extensions futures.

### Préférences Utilisateur
- Langage: Français
- Style: Serveur school roleplay
- Modération stricte avec système d'avertissements progressifs
- Logs détaillés pour transparence

## 🔐 Sécurité
- Token stocké dans les variables d'environnement (DISCORD_BOT_TOKEN)
- Vérifications de permissions pour chaque commande
- Système de blacklist pour utilisateurs problématiques
- Logs de toutes les actions de modération
- Protection contre raid avec lockdown automatique
- Hiérarchie des rôles respectée (impossible de kick/ban un rôle supérieur)

## ⚠️ Instructions Importantes

### Activation des Privileged Intents (OBLIGATOIRE)
Le bot nécessite les Privileged Gateway Intents pour fonctionner. Voir `SETUP_GUIDE.md` pour les instructions détaillées.

**Si le bot affiche une erreur au démarrage**, suivez ces étapes:
1. Allez sur https://discord.com/developers/applications
2. Sélectionnez votre bot
3. Activez: PRESENCE INTENT, SERVER MEMBERS INTENT, MESSAGE CONTENT INTENT
4. Relancez le bot

## 🎓 Utilisation pour School RP
Ce bot est optimisé pour les serveurs school roleplay avec:
- Modération adaptée au contexte éducatif
- Système de tickets pour les demandes d'élèves
- Protection contre le spam et comportements inappropriés
- Accueil personnalisé des nouveaux membres
