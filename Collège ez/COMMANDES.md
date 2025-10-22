# 📋 Liste des Commandes du Bot

## 🛡️ Modération (Staff)

### Sanctions
- `!kick @user [raison]` - Expulser un membre du serveur
- `!ban @user [raison]` - Bannir un membre du serveur
- `!unban <user_id> [raison]` - Débannir un membre (utiliser son ID Discord)
- `!mute @user [minutes] [raison]` - Mute temporaire (défaut: 60 min)
- `!unmute @user` - Retirer le mute d'un membre

### Avertissements
- `!warn @user [raison]` - Donner un avertissement
  - 3 warns = kick automatique
  - 5 warns = ban automatique
- `!warnings @user` - Voir les avertissements d'un membre
- `!clearwarns @user` - Supprimer tous les avertissements (admin)

### Nettoyage
- `!clear <nombre>` - Supprimer des messages (max: 100)

---

## 🎫 Système de Tickets

### Utilisateurs
- `!ticket [sujet]` - Créer un nouveau ticket
- `!close [raison]` - Fermer son ticket

### Staff
- `!claim` - Prendre en charge un ticket (exclusif)
- `!unclaim` - Libérer un ticket
- `!addtoticket @user` - Ajouter quelqu'un au ticket
- `!removefromticket @user` - Retirer quelqu'un du ticket
- `!close [raison]` - Fermer un ticket

---

## ⚙️ Configuration (Administrateurs)

### Canaux
- `!setwelcome #channel` - Canal de bienvenue
- `!setgoodbye #channel` - Canal d'au revoir
- `!setlog #channel` - Canal des logs de modération
- `!setticketcategory <ID>` - Catégorie pour les tickets
- `!setticketlog #channel` - Canal des logs de tickets

### Messages
- `!setwelcomemsg <message>` - Message de bienvenue personnalisé
  - Variables: `{user}`, `{server}`, `{count}`
  - Exemple: `Bienvenue {user} sur {server} ! Tu es le membre n°{count} 🎓`
- `!setgoodbyemsg <message>` - Message d'au revoir personnalisé

### Mots & Domaines Interdits
- `!addword <mot>` - Ajouter un mot interdit
- `!removeword <mot>` - Retirer un mot interdit
- `!listwords` - Voir tous les mots interdits
- `!adddomain <domaine>` - Bannir un domaine/lien
- `!removedomain <domaine>` - Débannir un domaine

### Blacklist Utilisateurs
- `!blacklist @user` - Blacklister un utilisateur (suppression auto des messages)
- `!unblacklist <user_id>` - Retirer de la blacklist

### Affichage
- `!config` - Voir toute la configuration actuelle

---

## 🚨 Anti-Raid (Admin)

- `!lockdown` - Verrouiller le serveur manuellement
- `!unlockdown` - Déverrouiller le serveur

**Note**: Le lockdown automatique s'active si plus de 5 membres rejoignent en 1 minute

---

## ℹ️ Aide

- `!help` - Afficher toutes les commandes avec descriptions

---

## 🎯 Exemples d'Utilisation

### Exemple 1: Configuration initiale
```
!setwelcome #bienvenue
!setlog #logs-mod
!setwelcomemsg Bienvenue {user} sur notre école RP ! 🎓
!addword insulte
!addword triche
```

### Exemple 2: Modération
```
!warn @User123 Langage inapproprié
!mute @Spammer 30 Spam dans le chat
!clear 50
```

### Exemple 3: Gestion de ticket
```
!ticket Problème avec mon personnage
!claim
!addtoticket @Moderateur2
!close Problème résolu
```

---

## 📊 Système d'Avertissements

| Warnings | Action Automatique |
|----------|-------------------|
| 1-2      | Aucune            |
| 3        | **Kick automatique** |
| 4        | Kick automatique  |
| 5+       | **Ban automatique** |

---

## 🔐 Permissions Requises

| Commande | Permission |
|----------|-----------|
| kick, ban, unban | `Ban Members` |
| mute, unmute | `Moderate Members` |
| warn, warnings | `Kick Members` |
| clear | `Manage Messages` |
| Configuration | `Administrator` |
| Tickets (staff) | `Kick Members` |

---

## 🎨 Variables pour Messages

Utilisez ces variables dans vos messages personnalisés:

- `{user}` - Mention de l'utilisateur (@User)
- `{server}` - Nom du serveur
- `{count}` - Nombre total de membres

**Exemple**:
```
!setwelcomemsg Bienvenue {user} ! 🎓 Notre école compte maintenant {count} élèves !
```
