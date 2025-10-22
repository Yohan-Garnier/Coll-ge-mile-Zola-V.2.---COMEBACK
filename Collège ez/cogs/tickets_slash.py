import discord
from discord import app_commands
from discord.ext import commands
from datetime import datetime
import asyncio
from io import BytesIO

class TicketTypeSelect(discord.ui.Select):
    def __init__(self, bot, config, tickets):
        self.bot = bot
        self.config = config
        self.tickets = tickets
        
        options = [
            discord.SelectOption(
                label="📝 Inscription Élève",
                description="Inscription d'un nouvel élève",
                emoji="✏️",
                value="inscription"
            ),
            discord.SelectOption(
                label="📋 Demande de Certificat",
                description="Certificat de scolarité, diplôme...",
                emoji="📄",
                value="certificat"
            ),
            discord.SelectOption(
                label="🏥 Absence/Retard",
                description="Justifier une absence ou un retard",
                emoji="🩺",
                value="absence"
            ),
            discord.SelectOption(
                label="📚 Orientation Scolaire",
                description="Conseils d'orientation, changement de filière",
                emoji="🎯",
                value="orientation"
            ),
            discord.SelectOption(
                label="🎭 Inscription Activité",
                description="Club, sport, atelier...",
                emoji="⚽",
                value="activite"
            ),
            discord.SelectOption(
                label="💼 Rendez-vous Administration",
                description="RDV avec direction, CPE, secrétariat",
                emoji="👔",
                value="rdv_admin"
            ),
            discord.SelectOption(
                label="🛠️ Support Technique",
                description="Problème technique, bug",
                emoji="⚙️",
                value="support"
            ),
            discord.SelectOption(
                label="🚨 Signalement",
                description="Signaler un problème grave",
                emoji="⚠️",
                value="signalement"
            ),
            discord.SelectOption(
                label="💬 Autre Demande",
                description="Autre sujet",
                emoji="📩",
                value="autre"
            )
        ]
        super().__init__(placeholder="Choisissez le type de ticket...", options=options, min_values=1, max_values=1)
    
    async def callback(self, interaction: discord.Interaction):
        ticket_type = self.values[0]
        
        ticket_configs = {
            'inscription': ('ticket_category_inscription', '📝', 'Inscription', discord.Color.green()),
            'certificat': ('ticket_category_certificat', '📋', 'Certificat', discord.Color.blue()),
            'absence': ('ticket_category_absence', '🏥', 'Absence', discord.Color.orange()),
            'orientation': ('ticket_category_orientation', '📚', 'Orientation', discord.Color.purple()),
            'activite': ('ticket_category_activite', '🎭', 'Activité', discord.Color.gold()),
            'rdv_admin': ('ticket_category_rdv', '💼', 'RDV Admin', discord.Color.dark_blue()),
            'support': ('ticket_category_support', '🛠️', 'Support', discord.Color.red()),
            'signalement': ('ticket_category_signalement', '🚨', 'Signalement', discord.Color.dark_red()),
            'autre': ('ticket_category_autre', '💬', 'Autre', discord.Color.light_gray())
        }
        
        category_key, emoji, label, color = ticket_configs[ticket_type]
        
        if not self.config.get(category_key):
            return await interaction.response.send_message(
                f"❌ La catégorie {label} n'est pas configurée. Contactez un administrateur.",
                ephemeral=True
            )
        
        category = interaction.guild.get_channel(int(self.config[category_key]))
        if not category:
            return await interaction.response.send_message("❌ Catégorie introuvable.", ephemeral=True)
        
        for ticket_id, ticket_data in self.tickets.items():
            if ticket_data['author'] == interaction.user.id and ticket_data['type'] == ticket_type:
                channel = interaction.guild.get_channel(int(ticket_id))
                if channel:
                    return await interaction.response.send_message(
                        f"❌ Vous avez déjà un ticket {label} ouvert: {channel.mention}",
                        ephemeral=True
                    )
        
        await interaction.response.send_modal(TicketModal(self.bot, self.config, self.tickets, ticket_type, emoji, label, color))

class TicketModal(discord.ui.Modal):
    def __init__(self, bot, config, tickets, ticket_type, emoji, label, color):
        self.bot = bot
        self.config = config
        self.tickets = tickets
        self.ticket_type = ticket_type
        self.emoji = emoji
        self.label = label
        self.color = color
        
        super().__init__(title=f"Nouveau ticket - {label}")
        
        if ticket_type == "inscription":
            self.add_item(discord.ui.TextInput(label="Nom et Prénom", placeholder="Ex: Dupont Jean", max_length=100, required=True))
            self.add_item(discord.ui.TextInput(label="Classe demandée", placeholder="Ex: 6ème A, 3ème B...", max_length=50, required=True))
            self.add_item(discord.ui.TextInput(label="Date de naissance", placeholder="JJ/MM/AAAA", max_length=10, required=True))
            self.add_item(discord.ui.TextInput(label="Responsable légal", placeholder="Nom du parent/tuteur", max_length=100, required=True))
            self.add_item(discord.ui.TextInput(label="Téléphone RP", placeholder="06 XX XX XX XX", max_length=20, required=False))
        
        elif ticket_type == "certificat":
            self.add_item(discord.ui.TextInput(label="Type de document", placeholder="Certificat de scolarité, relevé de notes...", max_length=100, required=True))
            self.add_item(discord.ui.TextInput(label="Nom complet de l'élève", placeholder="Nom Prénom", max_length=100, required=True))
            self.add_item(discord.ui.TextInput(label="Classe", placeholder="Ex: 4ème C", max_length=50, required=True))
            self.add_item(discord.ui.TextInput(label="Motif de la demande", placeholder="Pour inscription, dossier CAF...", style=discord.TextStyle.paragraph, max_length=500, required=True))
        
        elif ticket_type == "absence":
            self.add_item(discord.ui.TextInput(label="Nom de l'élève", placeholder="Nom Prénom", max_length=100, required=True))
            self.add_item(discord.ui.TextInput(label="Classe", placeholder="Ex: 5ème A", max_length=50, required=True))
            self.add_item(discord.ui.TextInput(label="Date(s) d'absence", placeholder="Ex: 12/10/2024 ou du 12/10 au 15/10", max_length=100, required=True))
            self.add_item(discord.ui.TextInput(label="Motif", placeholder="Maladie, RDV médical, raisons familiales...", style=discord.TextStyle.paragraph, max_length=500, required=True))
            self.add_item(discord.ui.TextInput(label="Justificatif disponible ?", placeholder="Oui/Non - Si oui, précisez", max_length=100, required=False))
        
        elif ticket_type == "orientation":
            self.add_item(discord.ui.TextInput(label="Nom de l'élève", placeholder="Nom Prénom", max_length=100, required=True))
            self.add_item(discord.ui.TextInput(label="Classe actuelle", placeholder="Ex: 3ème B", max_length=50, required=True))
            self.add_item(discord.ui.TextInput(label="Sujet de la demande", placeholder="Changement de filière, conseils post-bac...", max_length=100, required=True))
            self.add_item(discord.ui.TextInput(label="Détails", placeholder="Expliquez votre situation et vos questions", style=discord.TextStyle.paragraph, max_length=1000, required=True))
        
        elif ticket_type == "activite":
            self.add_item(discord.ui.TextInput(label="Nom de l'élève", placeholder="Nom Prénom", max_length=100, required=True))
            self.add_item(discord.ui.TextInput(label="Classe", placeholder="Ex: 6ème C", max_length=50, required=True))
            self.add_item(discord.ui.TextInput(label="Activité souhaitée", placeholder="Club théâtre, football, chorale...", max_length=100, required=True))
            self.add_item(discord.ui.TextInput(label="Motivation", placeholder="Pourquoi voulez-vous rejoindre cette activité ?", style=discord.TextStyle.paragraph, max_length=500, required=True))
        
        elif ticket_type == "rdv_admin":
            self.add_item(discord.ui.TextInput(label="Personne concernée", placeholder="Direction, CPE, Secrétariat...", max_length=100, required=True))
            self.add_item(discord.ui.TextInput(label="Votre nom", placeholder="Nom Prénom (élève ou parent)", max_length=100, required=True))
            self.add_item(discord.ui.TextInput(label="Objet du RDV", placeholder="De quoi souhaitez-vous discuter ?", max_length=150, required=True))
            self.add_item(discord.ui.TextInput(label="Disponibilités", placeholder="Ex: Lundi et mardi après-midi", style=discord.TextStyle.paragraph, max_length=300, required=True))
        
        elif ticket_type == "support":
            self.add_item(discord.ui.TextInput(label="Sujet", placeholder="Décrivez brièvement le problème", max_length=100, required=True))
            self.add_item(discord.ui.TextInput(label="Description détaillée", placeholder="Expliquez le problème en détail", style=discord.TextStyle.paragraph, max_length=1000, required=True))
        
        elif ticket_type == "signalement":
            self.add_item(discord.ui.TextInput(label="Type de signalement", placeholder="Harcèlement, violence, autre...", max_length=100, required=True))
            self.add_item(discord.ui.TextInput(label="Description", placeholder="Décrivez la situation (rester anonyme possible)", style=discord.TextStyle.paragraph, max_length=1000, required=True))
            self.add_item(discord.ui.TextInput(label="Date/Lieu", placeholder="Quand et où s'est passé l'incident ?", max_length=200, required=False))
        
        else:
            self.add_item(discord.ui.TextInput(label="Sujet", placeholder="De quoi s'agit-il ?", max_length=100, required=True))
            self.add_item(discord.ui.TextInput(label="Description", placeholder="Expliquez votre demande", style=discord.TextStyle.paragraph, max_length=1000, required=True))
    
    async def on_submit(self, interaction: discord.Interaction):
        await interaction.response.defer(ephemeral=True)
        
        ticket_configs = {
            'inscription': 'ticket_category_inscription',
            'certificat': 'ticket_category_certificat',
            'absence': 'ticket_category_absence',
            'orientation': 'ticket_category_orientation',
            'activite': 'ticket_category_activite',
            'rdv_admin': 'ticket_category_rdv',
            'support': 'ticket_category_support',
            'signalement': 'ticket_category_signalement',
            'autre': 'ticket_category_autre'
        }
        
        category_key = ticket_configs[self.ticket_type]
        category = interaction.guild.get_channel(int(self.config[category_key]))
        ticket_name = f"{self.ticket_type}-{interaction.user.name}-{len(self.tickets) + 1}"
        
        overwrites = {
            interaction.guild.default_role: discord.PermissionOverwrite(view_channel=False),
            interaction.user: discord.PermissionOverwrite(view_channel=True, send_messages=True),
            interaction.guild.me: discord.PermissionOverwrite(view_channel=True, send_messages=True)
        }
        
        for role in interaction.guild.roles:
            if role.permissions.administrator or role.permissions.manage_guild:
                overwrites[role] = discord.PermissionOverwrite(view_channel=True, send_messages=True)
        
        try:
            ticket_channel = await category.create_text_channel(
                name=ticket_name,
                overwrites=overwrites
            )
        except Exception as e:
            return await interaction.followup.send(f"❌ Erreur: {e}", ephemeral=True)
        
        embed = discord.Embed(
            title=f"{self.emoji} {self.label}",
            description=f"Bienvenue {interaction.user.mention} !\n\nUn membre de l'équipe va traiter votre demande rapidement.",
            color=self.color,
            timestamp=datetime.now()
        )
        
        ticket_info = {}
        for item in self.children:
            if isinstance(item, discord.ui.TextInput) and item.value:
                embed.add_field(name=f"📋 {item.label}", value=item.value, inline=False)
                ticket_info[item.label] = item.value
        
        embed.add_field(name="⚙️ Actions", value="Le staff peut utiliser `/claim` pour prendre en charge.\nUtilisez `/close` pour fermer ce ticket.", inline=False)
        embed.set_footer(text=f"Ticket créé par {interaction.user.display_name}", icon_url=interaction.user.display_avatar.url)
        
        self.tickets[str(ticket_channel.id)] = {
            'author': interaction.user.id,
            'type': self.ticket_type,
            'created_at': datetime.now().isoformat(),
            'claimed_by': None,
            'info': ticket_info
        }
        
        await ticket_channel.send(embed=embed)
        await interaction.followup.send(f"✅ Ticket créé: {ticket_channel.mention}", ephemeral=True)
        
        if self.config.get('ticket_log_channel'):
            log_channel = interaction.guild.get_channel(int(self.config['ticket_log_channel']))
            if log_channel:
                log_embed = discord.Embed(
                    title=f"📝 Nouveau ticket - {self.label}",
                    description=f"**Créateur:** {interaction.user.mention}\n**Type:** {self.emoji} {self.ticket_type}\n**Canal:** {ticket_channel.mention}",
                    color=self.color,
                    timestamp=datetime.now()
                )
                await log_channel.send(embed=log_embed)

class TicketPanelView(discord.ui.View):
    def __init__(self, bot, config, tickets):
        super().__init__(timeout=None)
        self.add_item(TicketTypeSelect(bot, config, tickets))

class TicketsSlash(commands.Cog):
    def __init__(self, bot, config, tickets):
        self.bot = bot
        self.config = config
        self.tickets = tickets
    
    @app_commands.command(name='setup_tickets', description='[ADMIN] Configurer le système de tickets')
    @app_commands.checks.has_permissions(administrator=True)
    @app_commands.describe(
        inscription='ID catégorie Inscriptions',
        certificat='ID catégorie Certificats',
        absence='ID catégorie Absences',
        orientation='ID catégorie Orientation',
        activite='ID catégorie Activités',
        rdv='ID catégorie RDV Admin',
        support='ID catégorie Support',
        signalement='ID catégorie Signalements',
        autre='ID catégorie Autres',
        logs='ID canal de logs'
    )
    async def setup_tickets(
        self, 
        interaction: discord.Interaction,
        inscription: str,
        certificat: str,
        absence: str,
        orientation: str,
        activite: str,
        rdv: str,
        support: str,
        signalement: str,
        autre: str,
        logs: str = None
    ):
        self.config['ticket_category_inscription'] = inscription
        self.config['ticket_category_certificat'] = certificat
        self.config['ticket_category_absence'] = absence
        self.config['ticket_category_orientation'] = orientation
        self.config['ticket_category_activite'] = activite
        self.config['ticket_category_rdv'] = rdv
        self.config['ticket_category_support'] = support
        self.config['ticket_category_signalement'] = signalement
        self.config['ticket_category_autre'] = autre
        if logs:
            self.config['ticket_log_channel'] = logs
        
        embed = discord.Embed(
            title="✅ Configuration des tickets",
            description="Le système de tickets a été configuré avec succès !",
            color=discord.Color.green()
        )
        embed.add_field(name="📝 Inscriptions", value=f"<#{inscription}>", inline=True)
        embed.add_field(name="📋 Certificats", value=f"<#{certificat}>", inline=True)
        embed.add_field(name="🏥 Absences", value=f"<#{absence}>", inline=True)
        embed.add_field(name="📚 Orientation", value=f"<#{orientation}>", inline=True)
        embed.add_field(name="🎭 Activités", value=f"<#{activite}>", inline=True)
        embed.add_field(name="💼 RDV Admin", value=f"<#{rdv}>", inline=True)
        embed.add_field(name="🛠️ Support", value=f"<#{support}>", inline=True)
        embed.add_field(name="🚨 Signalements", value=f"<#{signalement}>", inline=True)
        embed.add_field(name="💬 Autres", value=f"<#{autre}>", inline=True)
        if logs:
            embed.add_field(name="📋 Logs", value=f"<#{logs}>", inline=False)
        
        await interaction.response.send_message(embed=embed, ephemeral=True)
    
    @app_commands.command(name='panel_tickets', description='[ADMIN] Créer le panel de tickets')
    @app_commands.checks.has_permissions(administrator=True)
    async def create_panel(self, interaction: discord.Interaction):
        embed = discord.Embed(
            title="🎓 Système de Tickets - Collège Émile Zola V.2.",
            description=(
                "Bienvenue dans le système de gestion des demandes !\n\n"
                "**Sélectionnez le type de demande ci-dessous :**\n\n"
                "📝 **Inscription Élève** - Inscrire un nouvel élève\n"
                "📋 **Certificat** - Demander un document officiel\n"
                "🏥 **Absence/Retard** - Justifier une absence\n"
                "📚 **Orientation** - Conseils d'orientation scolaire\n"
                "🎭 **Activité** - Inscription club/sport/atelier\n"
                "💼 **RDV Administration** - Prendre rendez-vous\n"
                "🛠️ **Support Technique** - Problème technique\n"
                "🚨 **Signalement** - Signaler un problème grave\n"
                "💬 **Autre Demande** - Autre sujet\n\n"
                "Un membre de l'équipe vous répondra rapidement."
            ),
            color=discord.Color.blue()
        )
        embed.set_thumbnail(url=interaction.guild.icon.url if interaction.guild.icon else None)
        embed.set_footer(text="Collège Émile Zola V.2.• Système de tickets")
        
        view = TicketPanelView(self.bot, self.config, self.tickets)
        await interaction.response.send_message("✅ Panel envoyé dans ce salon.", ephemeral=True)
        await interaction.channel.send(embed=embed, view=view)
    
    @app_commands.command(name='claim', description='Prendre en charge un ticket')
    @app_commands.checks.has_permissions(kick_members=True)
    async def claim_ticket(self, interaction: discord.Interaction):
        ticket_id = str(interaction.channel.id)
        if ticket_id not in self.tickets:
            return await interaction.response.send_message(
                "❌ Cette commande ne fonctionne que dans un ticket.",
                ephemeral=True
            )
        
        if self.tickets[ticket_id]['claimed_by']:
            claimer = interaction.guild.get_member(self.tickets[ticket_id]['claimed_by'])
            return await interaction.response.send_message(
                f"❌ Ce ticket est déjà pris en charge par {claimer.mention if claimer else 'Inconnu'}",
                ephemeral=True
            )
        
        self.tickets[ticket_id]['claimed_by'] = interaction.user.id
        
        embed = discord.Embed(
            title="✅ Ticket pris en charge",
            description=f"{interaction.user.mention} s'occupe de ce ticket.",
            color=discord.Color.green(),
            timestamp=datetime.now()
        )
        await interaction.response.send_message(embed=embed)
    
    @app_commands.command(name='unclaim', description='Libérer un ticket')
    @app_commands.checks.has_permissions(kick_members=True)
    async def unclaim_ticket(self, interaction: discord.Interaction):
        ticket_id = str(interaction.channel.id)
        if ticket_id not in self.tickets:
            return await interaction.response.send_message(
                "❌ Cette commande ne fonctionne que dans un ticket.",
                ephemeral=True
            )
        
        if not self.tickets[ticket_id]['claimed_by']:
            return await interaction.response.send_message(
                "❌ Ce ticket n'est pris en charge par personne.",
                ephemeral=True
            )
        
        if self.tickets[ticket_id]['claimed_by'] != interaction.user.id and not interaction.user.guild_permissions.administrator:
            return await interaction.response.send_message(
                "❌ Vous ne pouvez pas libérer ce ticket (vous ne l'avez pas claim).",
                ephemeral=True
            )
        
        self.tickets[ticket_id]['claimed_by'] = None
        
        embed = discord.Embed(
            title="🔓 Ticket libéré",
            description=f"{interaction.user.mention} a libéré ce ticket.",
            color=discord.Color.orange(),
            timestamp=datetime.now()
        )
        await interaction.response.send_message(embed=embed)
    
    @app_commands.command(name='close', description='Fermer un ticket')
    @app_commands.describe(raison='Raison de la fermeture')
    async def close_ticket(self, interaction: discord.Interaction, raison: str = "Aucune raison fournie"):
        ticket_id = str(interaction.channel.id)
        if ticket_id not in self.tickets:
            return await interaction.response.send_message(
                "❌ Cette commande ne fonctionne que dans un ticket.",
                ephemeral=True
            )
        
        ticket_data = self.tickets[ticket_id]
        author = interaction.guild.get_member(ticket_data['author'])
        
        if interaction.user.id != ticket_data['author'] and not interaction.user.guild_permissions.kick_members:
            return await interaction.response.send_message(
                "❌ Seul le créateur du ticket ou le staff peut le fermer.",
                ephemeral=True
            )
        
        await interaction.response.defer(ephemeral=True)
        
        if self.config.get('ticket_log_channel'):
            log_channel = interaction.guild.get_channel(int(self.config['ticket_log_channel']))
            if log_channel:
                messages = []
                async for message in interaction.channel.history(limit=200, oldest_first=True):
                    timestamp = message.created_at.strftime('%Y-%m-%d %H:%M')
                    content = message.content if message.content else "[Aucun contenu texte]"
                    messages.append(f"[{timestamp}] {message.author.display_name}: {content}")
                
                transcript = "\n".join(messages)
                
                log_embed = discord.Embed(
                    title=f"🗑️ Ticket fermé - {ticket_data['type'].upper()}",
                    description=f"**Créateur:** {author.mention if author else 'Inconnu'}\n**Type:** {ticket_data['type']}\n**Fermé par:** {interaction.user.mention}\n**Raison:** {raison}",
                    color=discord.Color.red(),
                    timestamp=datetime.now()
                )
                
                if 'info' in ticket_data:
                    info_text = "\n".join([f"**{k}:** {v}" for k, v in ticket_data['info'].items()])
                    log_embed.add_field(name="📋 Informations", value=info_text[:1024], inline=False)
                
                transcript_bytes = BytesIO(transcript.encode('utf-8'))
                file = discord.File(fp=transcript_bytes, filename=f"ticket-{interaction.channel.name}.txt")
                
                try:
                    await log_channel.send(embed=log_embed, file=file)
                except Exception as e:
                    print(f"Erreur lors de l'envoi du log: {e}")
        
        await interaction.channel.send(
            f"🗑️ Ticket fermé par {interaction.user.mention}. Raison: {raison}\nSuppression dans 5 secondes..."
        )
        
        del self.tickets[ticket_id]
        
        await asyncio.sleep(5)
        try:
            await interaction.channel.delete(reason=f"Ticket fermé: {raison}")
        except discord.Forbidden:
            await interaction.followup.send("❌ Je n'ai pas les permissions pour supprimer ce canal.", ephemeral=True)
    
    @app_commands.command(name='addtoticket', description='Ajouter quelqu\'un au ticket')
    @app_commands.describe(membre='Le membre à ajouter')
    @app_commands.checks.has_permissions(kick_members=True)
    async def add_to_ticket(self, interaction: discord.Interaction, membre: discord.Member):
        ticket_id = str(interaction.channel.id)
        if ticket_id not in self.tickets:
            return await interaction.response.send_message(
                "❌ Cette commande ne fonctionne que dans un ticket.",
                ephemeral=True
            )
        
        await interaction.channel.set_permissions(membre, view_channel=True, send_messages=True)
        await interaction.response.send_message(f"✅ {membre.mention} a été ajouté au ticket.", ephemeral=True)
    
    @app_commands.command(name='removefromticket', description='Retirer quelqu\'un du ticket')
    @app_commands.describe(membre='Le membre à retirer')
    @app_commands.checks.has_permissions(kick_members=True)
    async def remove_from_ticket(self, interaction: discord.Interaction, membre: discord.Member):
        ticket_id = str(interaction.channel.id)
        if ticket_id not in self.tickets:
            return await interaction.response.send_message(
                "❌ Cette commande ne fonctionne que dans un ticket.",
                ephemeral=True
            )
        
        ticket_data = self.tickets[ticket_id]
        if membre.id == ticket_data['author']:
            return await interaction.response.send_message(
                "❌ Vous ne pouvez pas retirer le créateur du ticket.",
                ephemeral=True
            )
        
        await interaction.channel.set_permissions(membre, overwrite=None)
        await interaction.response.send_message(f"✅ {membre.mention} a été retiré du ticket.", ephemeral=True)

async def setup(bot):
    await bot.add_cog(TicketsSlash(bot, {}, {}))