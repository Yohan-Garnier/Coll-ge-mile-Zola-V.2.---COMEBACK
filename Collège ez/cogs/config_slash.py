import discord
from discord import app_commands
from discord.ext import commands
import json

class ConfigSlash(commands.Cog):
    def __init__(self, bot, config):
        self.bot = bot
        self.config = config
    
    def save_config(self):
        with open('config.json', 'w', encoding='utf-8') as f:
            json.dump(self.config, f, indent=4, ensure_ascii=False)
    
    config_group = app_commands.Group(name="config", description="Commandes de configuration")
    
    @config_group.command(name="bienvenue", description="Définir le canal de bienvenue")
    @app_commands.describe(canal="Le canal où envoyer les messages de bienvenue")
    async def set_welcome(self, interaction: discord.Interaction, canal: discord.TextChannel):
        if not interaction.user.guild_permissions.administrator:
            return await interaction.response.send_message("❌ Seuls les administrateurs peuvent configurer le bot.", ephemeral=True)
        
        self.config['welcome_channel'] = str(canal.id)
        self.save_config()
        await interaction.response.send_message(f"✅ Canal de bienvenue défini sur {canal.mention}")
    
    @config_group.command(name="au-revoir", description="Définir le canal d'au revoir")
    @app_commands.describe(canal="Le canal où envoyer les messages d'au revoir")
    async def set_goodbye(self, interaction: discord.Interaction, canal: discord.TextChannel):
        if not interaction.user.guild_permissions.administrator:
            return await interaction.response.send_message("❌ Seuls les administrateurs peuvent configurer le bot.", ephemeral=True)
        
        self.config['goodbye_channel'] = str(canal.id)
        self.save_config()
        await interaction.response.send_message(f"✅ Canal d'au revoir défini sur {canal.mention}")
    
    @config_group.command(name="logs", description="Définir le canal des logs de modération")
    @app_commands.describe(canal="Le canal où envoyer les logs")
    async def set_log(self, interaction: discord.Interaction, canal: discord.TextChannel):
        if not interaction.user.guild_permissions.administrator:
            return await interaction.response.send_message("❌ Seuls les administrateurs peuvent configurer le bot.", ephemeral=True)
        
        self.config['log_channel'] = str(canal.id)
        self.save_config()
        await interaction.response.send_message(f"✅ Canal de logs défini sur {canal.mention}")
    
    @config_group.command(name="categorie-tickets", description="Définir la catégorie pour les tickets")
    @app_commands.describe(category_id="L'ID de la catégorie pour les tickets")
    async def set_ticket_category(self, interaction: discord.Interaction, category_id: str):
        if not interaction.user.guild_permissions.administrator:
            return await interaction.response.send_message("❌ Seuls les administrateurs peuvent configurer le bot.", ephemeral=True)
        
        try:
            category = interaction.guild.get_channel(int(category_id))
            if not category or not isinstance(category, discord.CategoryChannel):
                return await interaction.response.send_message("❌ Catégorie invalide.", ephemeral=True)
            self.config['ticket_category'] = category_id
            self.save_config()
            await interaction.response.send_message(f"✅ Catégorie de tickets définie sur {category.name}")
        except:
            await interaction.response.send_message("❌ ID de catégorie invalide.", ephemeral=True)
    
    @config_group.command(name="logs-tickets", description="Définir le canal des logs de tickets")
    @app_commands.describe(canal="Le canal où envoyer les logs de tickets")
    async def set_ticket_log(self, interaction: discord.Interaction, canal: discord.TextChannel):
        if not interaction.user.guild_permissions.administrator:
            return await interaction.response.send_message("❌ Seuls les administrateurs peuvent configurer le bot.", ephemeral=True)
        
        self.config['ticket_log_channel'] = str(canal.id)
        self.save_config()
        await interaction.response.send_message(f"✅ Canal de logs de tickets défini sur {canal.mention}")
    
    @config_group.command(name="message-bienvenue", description="Personnaliser le message de bienvenue")
    @app_commands.describe(message="Le message de bienvenue (variables: {user}, {server}, {count})")
    async def set_welcome_message(self, interaction: discord.Interaction, message: str):
        if not interaction.user.guild_permissions.administrator:
            return await interaction.response.send_message("❌ Seuls les administrateurs peuvent configurer le bot.", ephemeral=True)
        
        self.config['welcome_message'] = message
        self.save_config()
        await interaction.response.send_message(f"✅ Message de bienvenue défini:\n{message}\n\n*Variables disponibles: {{user}}, {{server}}, {{count}}*")
    
    @config_group.command(name="message-au-revoir", description="Personnaliser le message d'au revoir")
    @app_commands.describe(message="Le message d'au revoir (variables: {user}, {server}, {count})")
    async def set_goodbye_message(self, interaction: discord.Interaction, message: str):
        if not interaction.user.guild_permissions.administrator:
            return await interaction.response.send_message("❌ Seuls les administrateurs peuvent configurer le bot.", ephemeral=True)
        
        self.config['goodbye_message'] = message
        self.save_config()
        await interaction.response.send_message(f"✅ Message d'au revoir défini:\n{message}\n\n*Variables disponibles: {{user}}, {{server}}, {{count}}*")
    
    @config_group.command(name="voir", description="Voir la configuration actuelle")
    async def show_config(self, interaction: discord.Interaction):
        if not interaction.user.guild_permissions.administrator:
            return await interaction.response.send_message("❌ Seuls les administrateurs peuvent voir la configuration.", ephemeral=True)
        
        embed = discord.Embed(
            title="⚙️ Configuration du bot",
            color=discord.Color.blue()
        )
        
        welcome_ch = interaction.guild.get_channel(int(self.config['welcome_channel'])) if self.config.get('welcome_channel') else None
        goodbye_ch = interaction.guild.get_channel(int(self.config['goodbye_channel'])) if self.config.get('goodbye_channel') else None
        log_ch = interaction.guild.get_channel(int(self.config['log_channel'])) if self.config.get('log_channel') else None
        
        embed.add_field(
            name="📢 Canaux",
            value=f"**Bienvenue:** {welcome_ch.mention if welcome_ch else 'Non configuré'}\n**Au revoir:** {goodbye_ch.mention if goodbye_ch else 'Non configuré'}\n**Logs:** {log_ch.mention if log_ch else 'Non configuré'}",
            inline=False
        )
        
        embed.add_field(
            name="🚫 Modération auto",
            value=f"**Mots interdits:** {len(self.config['banned_words'])}\n**Domaines bannis:** {len(self.config['banned_domains'])}\n**Users blacklistés:** {len(self.config['blacklisted_users'])}",
            inline=True
        )
        
        embed.add_field(
            name="🛡️ Anti-raid",
            value=f"**Activé:** {'Oui' if self.config['anti_raid']['enabled'] else 'Non'}\n**Max joins/min:** {self.config['anti_raid']['max_joins_per_minute']}",
            inline=True
        )
        
        await interaction.response.send_message(embed=embed)
    
    moderation_group = app_commands.Group(name="moderation", description="Configuration de la modération automatique")
    
    @moderation_group.command(name="ajouter-mot", description="Ajouter un mot interdit")
    @app_commands.describe(mot="Le mot à interdire")
    async def add_banned_word(self, interaction: discord.Interaction, mot: str):
        if not interaction.user.guild_permissions.administrator:
            return await interaction.response.send_message("❌ Seuls les administrateurs peuvent configurer la modération.", ephemeral=True)
        
        if mot not in self.config['banned_words']:
            self.config['banned_words'].append(mot)
            self.save_config()
            await interaction.response.send_message(f"✅ Mot interdit ajouté: ||{mot}||")
        else:
            await interaction.response.send_message(f"❌ Ce mot est déjà dans la liste.", ephemeral=True)
    
    @moderation_group.command(name="retirer-mot", description="Retirer un mot interdit")
    @app_commands.describe(mot="Le mot à retirer de la liste")
    async def remove_banned_word(self, interaction: discord.Interaction, mot: str):
        if not interaction.user.guild_permissions.administrator:
            return await interaction.response.send_message("❌ Seuls les administrateurs peuvent configurer la modération.", ephemeral=True)
        
        if mot in self.config['banned_words']:
            self.config['banned_words'].remove(mot)
            self.save_config()
            await interaction.response.send_message(f"✅ Mot retiré de la liste: ||{mot}||")
        else:
            await interaction.response.send_message(f"❌ Ce mot n'est pas dans la liste.", ephemeral=True)
    
    @moderation_group.command(name="liste-mots", description="Voir la liste des mots interdits")
    async def list_banned_words(self, interaction: discord.Interaction):
        if not interaction.user.guild_permissions.administrator:
            return await interaction.response.send_message("❌ Seuls les administrateurs peuvent voir cette liste.", ephemeral=True)
        
        if not self.config['banned_words']:
            return await interaction.response.send_message("📝 Aucun mot interdit configuré.", ephemeral=True)
        
        words = ', '.join([f"||{w}||" for w in self.config['banned_words']])
        embed = discord.Embed(
            title="📝 Mots interdits",
            description=words,
            color=discord.Color.orange()
        )
        await interaction.response.send_message(embed=embed, ephemeral=True)
    
    @moderation_group.command(name="ajouter-domaine", description="Bannir un domaine/lien")
    @app_commands.describe(domaine="Le domaine à bannir")
    async def add_banned_domain(self, interaction: discord.Interaction, domaine: str):
        if not interaction.user.guild_permissions.administrator:
            return await interaction.response.send_message("❌ Seuls les administrateurs peuvent configurer la modération.", ephemeral=True)
        
        if domaine not in self.config['banned_domains']:
            self.config['banned_domains'].append(domaine)
            self.save_config()
            await interaction.response.send_message(f"✅ Domaine banni ajouté: {domaine}")
        else:
            await interaction.response.send_message(f"❌ Ce domaine est déjà dans la liste.", ephemeral=True)
    
    @moderation_group.command(name="retirer-domaine", description="Débannir un domaine/lien")
    @app_commands.describe(domaine="Le domaine à débannir")
    async def remove_banned_domain(self, interaction: discord.Interaction, domaine: str):
        if not interaction.user.guild_permissions.administrator:
            return await interaction.response.send_message("❌ Seuls les administrateurs peuvent configurer la modération.", ephemeral=True)
        
        if domaine in self.config['banned_domains']:
            self.config['banned_domains'].remove(domaine)
            self.save_config()
            await interaction.response.send_message(f"✅ Domaine retiré: {domaine}")
        else:
            await interaction.response.send_message(f"❌ Ce domaine n'est pas dans la liste.", ephemeral=True)
    
    @moderation_group.command(name="blacklist", description="Blacklister un utilisateur")
    @app_commands.describe(utilisateur="L'utilisateur à blacklister")
    async def blacklist_user(self, interaction: discord.Interaction, utilisateur: discord.User):
        if not interaction.user.guild_permissions.administrator:
            return await interaction.response.send_message("❌ Seuls les administrateurs peuvent blacklister.", ephemeral=True)
        
        if utilisateur.id not in self.config['blacklisted_users']:
            self.config['blacklisted_users'].append(utilisateur.id)
            self.save_config()
            await interaction.response.send_message(f"✅ Utilisateur blacklisté: {utilisateur.mention}")
        else:
            await interaction.response.send_message(f"❌ Cet utilisateur est déjà blacklisté.", ephemeral=True)
    
    @moderation_group.command(name="unblacklist", description="Retirer de la blacklist")
    @app_commands.describe(user_id="L'ID de l'utilisateur à retirer")
    async def unblacklist_user(self, interaction: discord.Interaction, user_id: str):
        if not interaction.user.guild_permissions.administrator:
            return await interaction.response.send_message("❌ Seuls les administrateurs peuvent retirer de la blacklist.", ephemeral=True)
        
        try:
            uid = int(user_id)
            if uid in self.config['blacklisted_users']:
                self.config['blacklisted_users'].remove(uid)
                self.save_config()
                await interaction.response.send_message(f"✅ Utilisateur retiré de la blacklist.")
            else:
                await interaction.response.send_message(f"❌ Cet utilisateur n'est pas blacklisté.", ephemeral=True)
        except:
            await interaction.response.send_message("❌ ID utilisateur invalide.", ephemeral=True)
    
    @app_commands.command(name="lockdown", description="Verrouiller le serveur manuellement")
    async def manual_lockdown(self, interaction: discord.Interaction):
        if not interaction.user.guild_permissions.administrator:
            return await interaction.response.send_message("❌ Seuls les administrateurs peuvent faire un lockdown.", ephemeral=True)
        
        await interaction.response.defer()
        
        for channel in interaction.guild.text_channels:
            try:
                overwrite = channel.overwrites_for(interaction.guild.default_role)
                overwrite.send_messages = False
                await channel.set_permissions(interaction.guild.default_role, overwrite=overwrite)
            except:
                pass
        
        await interaction.followup.send("🔒 Lockdown manuel activé.")
    
    @app_commands.command(name="unlockdown", description="Déverrouiller le serveur")
    async def manual_unlockdown(self, interaction: discord.Interaction):
        if not interaction.user.guild_permissions.administrator:
            return await interaction.response.send_message("❌ Seuls les administrateurs peuvent retirer le lockdown.", ephemeral=True)
        
        await interaction.response.defer()
        
        for channel in interaction.guild.text_channels:
            try:
                overwrite = channel.overwrites_for(interaction.guild.default_role)
                overwrite.send_messages = None
                await channel.set_permissions(interaction.guild.default_role, overwrite=overwrite)
            except:
                pass
        
        await interaction.followup.send("🔓 Lockdown désactivé manuellement.")
    
    @app_commands.command(name="aide", description="Afficher l'aide des commandes")
    async def help_command(self, interaction: discord.Interaction):
        embed = discord.Embed(
            title="📚 Commandes du Bot de Modération",
            description="**Toutes les commandes sont en slash commands (/)**",
            color=discord.Color.purple()
        )
        
        embed.add_field(
            name="🛡️ Modération",
            value="```/expulser - Expulser un membre\n/bannir - Bannir un membre\n/debannir - Débannir\n/mute - Rendre muet\n/unmute - Retirer le mute\n/avertir - Avertir\n/avertissements - Voir les warns\n/nettoyer - Supprimer messages```",
            inline=False
        )
        
        embed.add_field(
            name="🎫 Tickets",
            value="```/panel-tickets - Créer le panel\n/ajouter-au-ticket - Ajouter membre\n/retirer-du-ticket - Retirer membre```",
            inline=False
        )
        
        embed.add_field(
            name="⚙️ Configuration",
            value="```/config bienvenue - Canal bienvenue\n/config logs - Canal logs\n/config voir - Voir config\n/moderation ajouter-mot - Mot interdit\n/moderation blacklist - Blacklist user```",
            inline=False
        )
        
        embed.add_field(
            name="🚨 Anti-raid",
            value="```/lockdown - Verrouiller\n/unlockdown - Déverrouiller```",
            inline=False
        )
        
        embed.set_footer(text="Bot de modération pour school RP • Commandes en français")
        
        await interaction.response.send_message(embed=embed, ephemeral=True)
