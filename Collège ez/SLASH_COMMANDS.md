# 📋 Guide des Slash Commands

## 🎯 Qu'est-ce qu'un Slash Command ?

Les slash commands sont les commandes modernes de Discord qui commencent par `/`. Elles offrent :
- ✅ Auto-complétion
- ✅ Descriptions intégrées
- ✅ Paramètres typés
- ✅ Interface intuitive

## 🛡️ Modération

### `/expulser`
Expulser un membre du serveur.

**Paramètres**:
- `membre` (requis) - Le membre à expulser
- `raison` (optionnel) - Raison de l'expulsion

**Exemple**: `/expulser membre:@User123 raison:Spam`

---

### `/bannir`
Bannir un membre du serveur.

**Paramètres**:
- `membre` (requis) - Le membre à bannir
- `raison` (optionnel) - Raison du bannissement

**Exemple**: `/bannir membre:@Spammer raison:Spam répété`

---

### `/debannir`
Débannir un utilisateur.

**Paramètres**:
- `user_id` (requis) - L'ID Discord de l'utilisateur
- `raison` (optionnel) - Raison du débannissement

**Exemple**: `/debannir user_id:123456789 raison:Appel accepté`

---

### `/mute`
Rendre muet un membre temporairement.

**Paramètres**:
- `membre` (requis) - Le membre à mute
- `duree` (optionnel, défaut: 60) - Durée en minutes
- `raison` (optionnel) - Raison du mute

**Exemple**: `/mute membre:@User duree:30 raison:Spam`

---

### `/unmute`
Retirer le mute d'un membre.

**Paramètres**:
- `membre` (requis) - Le membre à unmute

**Exemple**: `/unmute membre:@User`

---

### `/avertir`
Donner un avertissement à un membre.

**Paramètres**:
- `membre` (requis) - Le membre à avertir
- `raison` (optionnel) - Raison de l'avertissement

**Exemple**: `/avertir membre:@User raison:Langage inapproprié`

**Note**: 3 warns = kick auto, 5 warns = ban auto

---

### `/avertissements`
Voir les avertissements d'un membre.

**Paramètres**:
- `membre` (requis) - Le membre dont voir les warns

**Exemple**: `/avertissements membre:@User`

---

### `/supprimer-avertissements`
Supprimer tous les avertissements d'un membre (admin uniquement).

**Paramètres**:
- `membre` (requis) - Le membre dont supprimer les warns

**Exemple**: `/supprimer-avertissements membre:@User`

---

### `/nettoyer`
Supprimer plusieurs messages d'un coup.

**Paramètres**:
- `nombre` (requis) - Nombre de messages (1-100)

**Exemple**: `/nettoyer nombre:50`

---

## 🎫 Système de Tickets

### `/panel-tickets`
Créer un panel permanent de tickets avec bouton.

**Usage**: `/panel-tickets`

Cela crée un embed avec un bouton "Créer un Ticket" que les utilisateurs peuvent cliquer.

---

### `/ajouter-au-ticket`
Ajouter un membre à un ticket (staff uniquement).

**Paramètres**:
- `membre` (requis) - Le membre à ajouter

**Exemple**: `/ajouter-au-ticket membre:@Moderateur2`

---

### `/retirer-du-ticket`
Retirer un membre d'un ticket (staff uniquement).

**Paramètres**:
- `membre` (requis) - Le membre à retirer

**Exemple**: `/retirer-du-ticket membre:@User`

---

## ⚙️ Configuration - `/config`

### `/config bienvenue`
Définir le canal de bienvenue.

**Paramètres**:
- `canal` (requis) - Le canal pour les messages de bienvenue

**Exemple**: `/config bienvenue canal:#bienvenue`

---

### `/config au-revoir`
Définir le canal d'au revoir.

**Paramètres**:
- `canal` (requis) - Le canal pour les messages d'au revoir

**Exemple**: `/config au-revoir canal:#au-revoir`

---

### `/config logs`
Définir le canal des logs de modération.

**Paramètres**:
- `canal` (requis) - Le canal pour les logs

**Exemple**: `/config logs canal:#logs-mod`

---

### `/config categorie-tickets`
Définir la catégorie pour les tickets.

**Paramètres**:
- `category_id` (requis) - L'ID de la catégorie

**Exemple**: `/config categorie-tickets category_id:123456789`

**Comment obtenir l'ID**:
1. Activez le mode développeur (Paramètres > Avancé > Mode développeur)
2. Clic droit sur la catégorie > Copier l'identifiant

---

### `/config logs-tickets`
Définir le canal des logs de tickets.

**Paramètres**:
- `canal` (requis) - Le canal pour les logs de tickets

**Exemple**: `/config logs-tickets canal:#logs-tickets`

---

### `/config message-bienvenue`
Personnaliser le message de bienvenue.

**Paramètres**:
- `message` (requis) - Le message (variables: {user}, {server}, {count})

**Exemple**: `/config message-bienvenue message:Bienvenue {user} sur {server} ! 🎓 Tu es le membre n°{count}`

---

### `/config message-au-revoir`
Personnaliser le message d'au revoir.

**Paramètres**:
- `message` (requis) - Le message (variables: {user}, {server}, {count})

**Exemple**: `/config message-au-revoir message:Au revoir {user} ! Il reste {count} membres 👋`

---

### `/config voir`
Voir la configuration actuelle du bot.

**Usage**: `/config voir`

---

## 🚫 Modération Automatique - `/moderation`

### `/moderation ajouter-mot`
Ajouter un mot à la liste des mots interdits.

**Paramètres**:
- `mot` (requis) - Le mot à interdire

**Exemple**: `/moderation ajouter-mot mot:insulte`

---

### `/moderation retirer-mot`
Retirer un mot de la liste des mots interdits.

**Paramètres**:
- `mot` (requis) - Le mot à retirer

**Exemple**: `/moderation retirer-mot mot:insulte`

---

### `/moderation liste-mots`
Voir la liste des mots interdits.

**Usage**: `/moderation liste-mots`

---

### `/moderation ajouter-domaine`
Bannir un domaine/lien.

**Paramètres**:
- `domaine` (requis) - Le domaine à bannir

**Exemple**: `/moderation ajouter-domaine domaine:site-spam.com`

---

### `/moderation retirer-domaine`
Débannir un domaine/lien.

**Paramètres**:
- `domaine` (requis) - Le domaine à débannir

**Exemple**: `/moderation retirer-domaine domaine:site-spam.com`

---

### `/moderation blacklist`
Blacklister un utilisateur (tous ses messages seront supprimés).

**Paramètres**:
- `utilisateur` (requis) - L'utilisateur à blacklister

**Exemple**: `/moderation blacklist utilisateur:@Problematique`

---

### `/moderation unblacklist`
Retirer un utilisateur de la blacklist.

**Paramètres**:
- `user_id` (requis) - L'ID de l'utilisateur

**Exemple**: `/moderation unblacklist user_id:123456789`

---

## 🚨 Anti-Raid

### `/lockdown`
Verrouiller le serveur manuellement (empêche tout le monde d'écrire).

**Usage**: `/lockdown`

---

### `/unlockdown`
Déverrouiller le serveur.

**Usage**: `/unlockdown`

---

## ℹ️ Aide

### `/aide`
Afficher l'aide avec toutes les commandes.

**Usage**: `/aide`

---

## 🎨 Variables pour Messages

Utilisez ces variables dans vos messages personnalisés:

- `{user}` - Mention de l'utilisateur (@User)
- `{server}` - Nom du serveur
- `{count}` - Nombre total de membres

**Exemple**:
```
/config message-bienvenue message:Bienvenue {user} ! 🎓 Notre école compte maintenant {count} élèves sur {server} !
```

---

## 🔐 Permissions Requises

| Commande | Permission Discord |
|----------|-------------------|
| `/expulser`, `/bannir`, `/debannir` | Bannir des membres |
| `/mute`, `/unmute` | Modérer des membres |
| `/avertir`, `/avertissements` | Expulser des membres |
| `/nettoyer` | Gérer les messages |
| `/config *`, `/moderation *` | Administrateur |
| Tickets (staff) | Expulser des membres |

---

## 💡 Astuces

1. **Auto-complétion**: Tapez `/` et Discord vous montrera toutes les commandes
2. **Descriptions**: Survolez une commande pour voir sa description
3. **Paramètres**: Discord vous guide pour chaque paramètre requis
4. **Visibilité**: Utilisez les commandes partout, Discord gère la visibilité

---

## 🎯 Workflow Recommandé

### Configuration Initiale
1. `/config bienvenue canal:#bienvenue`
2. `/config au-revoir canal:#au-revoir`
3. `/config logs canal:#logs-mod`
4. `/config categorie-tickets category_id:<ID>`
5. `/config logs-tickets canal:#logs-tickets`
6. `/panel-tickets` (dans un canal dédié)
7. `/moderation ajouter-mot mot:insulte`

### Utilisation Quotidienne
- Modération: `/expulser`, `/bannir`, `/mute`, `/avertir`
- Nettoyage: `/nettoyer nombre:X`
- Tickets: Gérés via le panel avec boutons
- Configuration: `/config voir` pour vérifier

### Maintenance
- `/moderation liste-mots` pour vérifier les filtres
- `/avertissements membre:@User` pour suivre les warns
- `/config voir` pour auditer la config
