# 🤖 Bot Discord de Modération - School RP (Slash Commands)

Bot de modération complet en Python avec **slash commands (/)** pour serveur Discord school roleplay avec fonctionnalités avancées.

## ✨ Fonctionnalités

### 🛡️ Modération (Slash Commands)
- `/expulser` - Expulser un membre
- `/bannir` - Bannir un membre
- `/debannir` - Débannir un membre
- `/mute` - Rendre muet temporairement
- `/unmute` - Retirer le mute
- `/avertir` - Donner un avertissement
- `/avertissements` - Voir les avertissements
- `/supprimer-avertissements` - Supprimer les avertissements (admin)
- `/nettoyer` - Supprimer plusieurs messages

**Sanctions automatiques**:
- 3 avertissements → Expulsion automatique
- 5 avertissements → Bannissement automatique

### 🎫 Système de Tickets avec Panel
- **Panel permanent** avec bouton "Créer un Ticket"
- **Modal de création** avec sujet et description
- **Boutons de contrôle**:
  - ✋ Prendre en charge (exclusif)
  - 🔓 Libérer
  - 🗑️ Fermer
- **Transcription automatique** à la fermeture
- `/panel-tickets` - Créer le panel
- `/ajouter-au-ticket` - Ajouter un membre
- `/retirer-du-ticket` - Retirer un membre

### 🚨 Anti-Raid
- Détection automatique de raids (5+ membres/minute)
- Lockdown automatique du serveur
- `/lockdown` - Verrouiller manuellement
- `/unlockdown` - Déverrouiller

### 🤖 Auto-Modération
- Filtrage de mots interdits
- Blocage de domaines bannis
- Anti-spam et anti-flood
- Limitation des mentions (max 5)
- Blocage d'invitations Discord
- Blacklist utilisateurs

### 👋 Annonces Personnalisables
- Messages de bienvenue automatiques
- Messages de départ automatiques
- Variables : `{user}`, `{server}`, `{count}`

### ⚙️ Configuration Complète

#### Commandes `/config`:
- `/config bienvenue` - Canal de bienvenue
- `/config au-revoir` - Canal d'au revoir
- `/config logs` - Canal des logs
- `/config categorie-tickets` - Catégorie tickets
- `/config logs-tickets` - Logs tickets
- `/config message-bienvenue` - Message personnalisé
- `/config message-au-revoir` - Message personnalisé
- `/config voir` - Voir la configuration

#### Commandes `/moderation`:
- `/moderation ajouter-mot` - Ajouter mot interdit
- `/moderation retirer-mot` - Retirer mot interdit
- `/moderation liste-mots` - Liste des mots
- `/moderation ajouter-domaine` - Bannir domaine
- `/moderation retirer-domaine` - Débannir domaine
- `/moderation blacklist` - Blacklister user
- `/moderation unblacklist` - Retirer blacklist

## 🚀 Installation

1. **Configuration du token Discord**
   - Ajoutez votre token dans les secrets avec la clé `DISCORD_BOT_TOKEN`

2. **Activer les Privileged Intents (OBLIGATOIRE)**
   - Allez sur https://discord.com/developers/applications
   - Sélectionnez votre bot → onglet "Bot"
   - Activez : PRESENCE INTENT, SERVER MEMBERS INTENT, MESSAGE CONTENT INTENT

3. **Lancer le bot**
   ```bash
   python main.py
   ```

4. **Les slash commands seront automatiquement synchronisées avec Discord**

## 📋 Configuration Initiale

### 1. Créer le Panel de Tickets
```
/panel-tickets
```
Cela créera un panel permanent avec bouton pour créer des tickets.

### 2. Configurer les Canaux
```
/config bienvenue #bienvenue
/config au-revoir #au-revoir
/config logs #logs-moderation
```

### 3. Configurer les Tickets
```
/config categorie-tickets <ID_de_la_catégorie>
/config logs-tickets #logs-tickets
```

**Pour obtenir l'ID d'une catégorie**:
- Mode développeur Discord : Paramètres > Avancé > Mode développeur
- Clic droit sur la catégorie > Copier l'identifiant

### 4. Ajouter des Mots Interdits
```
/moderation ajouter-mot insulte
/moderation ajouter-mot spam
```

### 5. Vérifier la Configuration
```
/config voir
```

## 💡 Exemples d'Utilisation

### Modération
```
/expulser @User123 raison:Spam
/bannir @Spammer raison:Spam répété
/avertir @User raison:Langage inapproprié
/nettoyer nombre:50
```

### Tickets
1. L'utilisateur clique sur "Créer un Ticket" dans le panel
2. Il remplit le formulaire (sujet + description)
3. Un canal est créé automatiquement
4. Le staff peut :
   - Cliquer sur "Prendre en charge" (exclusif)
   - Utiliser `/ajouter-au-ticket @Mod2`
   - Cliquer sur "Fermer" quand résolu

### Configuration
```
/config message-bienvenue message:Bienvenue {user} sur {server} ! 🎓 Tu es le membre n°{count}
/moderation ajouter-mot triche
/moderation blacklist utilisateur:@Problematique
```

## 📊 Système d'Avertissements

| Warnings | Action Automatique |
|----------|-------------------|
| 1-2      | Aucune            |
| 3        | **Expulsion automatique** |
| 4        | Expulsion automatique  |
| 5+       | **Bannissement automatique** |

## 🔐 Permissions Requises

Le bot a besoin des permissions suivantes:
- Gérer les rôles
- Expulser des membres
- Bannir des membres
- Gérer les canaux
- Gérer les messages
- Gérer les webhooks
- Lire l'historique des messages

**Recommandation** : Donner la permission "Administrator" pour un fonctionnement optimal.

## 📝 Aide

```
/aide
```
Affiche toutes les commandes disponibles avec descriptions.

## 🎨 Variables pour Messages

Utilisez ces variables dans vos messages personnalisés:
- `{user}` - Mention de l'utilisateur (@User)
- `{server}` - Nom du serveur
- `{count}` - Nombre total de membres

## 🛠️ Technologies Utilisées
- **Python 3.11**
- **discord.py 2.6.4** avec slash commands
- **asyncio** - Gestion asynchrone
- **JSON** - Stockage configuration

## 🎓 Parfait pour School RP

Ce bot est spécialement conçu pour les serveurs de school roleplay avec:
- Interface moderne avec slash commands
- Panel de tickets intuitif avec boutons
- Modération stricte adaptée au contexte éducatif
- Protection contre le spam et le raid
- Accueil personnalisé des nouveaux membres

## 🌟 Nouveautés v2.0

- ✅ **Slash commands** : Toutes les commandes sont maintenant en `/`
- ✅ **Panel de tickets** : Bouton permanent pour créer des tickets
- ✅ **Interface moderne** : Boutons et modals Discord
- ✅ **100% Français** : Toutes les commandes et messages
- ✅ **Auto-sync** : Les commandes se synchronisent automatiquement
