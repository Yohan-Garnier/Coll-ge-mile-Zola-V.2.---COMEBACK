# 🚀 Guide de Configuration du Bot Discord

## ⚠️ Important - Activation des Privileged Intents

Pour que le bot fonctionne correctement, vous **DEVEZ** activer les Privileged Gateway Intents dans le Discord Developer Portal.

### Étapes à suivre :

1. **Allez sur le Discord Developer Portal**
   - Visitez: https://discord.com/developers/applications
   - Connectez-vous avec votre compte Discord

2. **Sélectionnez votre application**
   - Cliquez sur votre application bot (ou créez-en une nouvelle)

3. **Accédez aux paramètres du Bot**
   - Dans le menu de gauche, cliquez sur **"Bot"**

4. **Activez les Privileged Gateway Intents**
   - Descendez jusqu'à la section **"Privileged Gateway Intents"**
   - Activez les 3 options suivantes :
     - ✅ **PRESENCE INTENT**
     - ✅ **SERVER MEMBERS INTENT** (obligatoire pour anti-raid et bienvenue)
     - ✅ **MESSAGE CONTENT INTENT** (obligatoire pour auto-modération)

5. **Sauvegardez**
   - Cliquez sur **"Save Changes"** en bas de la page

6. **Relancez le bot**
   - Le bot devrait maintenant se connecter sans erreur

## 📝 Configuration Initiale du Serveur

Une fois le bot en ligne, configurez-le avec ces commandes (en tant qu'admin) :

### 1. Canaux de base
```
!setwelcome #bienvenue
!setgoodbye #au-revoir  
!setlog #logs-moderation
```

### 2. Système de tickets
```
!setticketcategory <ID_de_la_catégorie>
!setticketlog #logs-tickets
```

Pour obtenir l'ID d'une catégorie :
- Activez le mode développeur Discord (Paramètres > Avancé > Mode développeur)
- Clic droit sur la catégorie > Copier l'identifiant

### 3. Messages personnalisés
```
!setwelcomemsg Bienvenue {user} sur notre serveur {server} ! 🎓 Tu es le membre n°{count}
!setgoodbyemsg Au revoir {user} ! Il reste {count} membres sur {server} 👋
```

### 4. Modération automatique
```
!addword mot_interdit
!addword gros_mot
!adddomain site-spam.com
!blacklist @utilisateur_problematique
```

### 5. Vérifier la configuration
```
!config
```

## 🔗 Inviter le Bot sur votre Serveur

1. Dans le Developer Portal, allez dans **OAuth2 > URL Generator**
2. Cochez :
   - **SCOPES**: `bot`
   - **BOT PERMISSIONS**: `Administrator` (ou permissions spécifiques)
3. Copiez le lien généré et ouvrez-le dans votre navigateur
4. Sélectionnez votre serveur et autorisez le bot

## ✅ Vérification

Une fois configuré, testez :
- `!help` - Affiche toutes les commandes
- `!config` - Vérifie la configuration
- `!ticket test` - Crée un ticket de test

## 🆘 Problèmes Courants

### Le bot ne répond pas aux commandes
- Vérifiez que MESSAGE CONTENT INTENT est activé
- Vérifiez que le bot a les permissions nécessaires sur le serveur

### Le bot ne détecte pas les nouveaux membres
- Vérifiez que SERVER MEMBERS INTENT est activé

### Erreur "Privileged Intents Required"
- Suivez les instructions ci-dessus pour activer les intents

## 📞 Support

Pour toute question, utilisez la commande `!help` pour voir toutes les fonctionnalités disponibles.
