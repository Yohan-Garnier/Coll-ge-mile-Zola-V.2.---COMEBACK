import discord
from discord import app_commands
from discord.ext import commands
from datetime import datetime
import asyncio
from io import BytesIO


class TicketsSlash(commands.Cog):

    def __init__(self, bot, config, tickets):
        self.bot = bot
        self.config = config
        self.tickets = tickets

    @app_commands.command(name='ticket',
                          description='Créer un nouveau ticket de support')
    @app_commands.describe(sujet='Le sujet de votre ticket')
    async def create_ticket(self,
                            interaction: discord.Interaction,
                            sujet: str = "Support"):
        if not self.config.get('ticket_category'):
            return await interaction.response.send_message(
                "❌ Le système de tickets n'est pas configuré. Un admin doit utiliser `/config ticket_category <ID>`",
                ephemeral=True)

        category = interaction.guild.get_channel(
            int(self.config['ticket_category']))
        if not category:
            return await interaction.response.send_message(
                "❌ Catégorie de tickets introuvable.", ephemeral=True)

        # Vérifier si l'utilisateur a déjà un ticket ouvert
        for ticket_id, ticket_data in self.tickets.items():
            if ticket_data['author'] == interaction.user.id:
                channel = interaction.guild.get_channel(int(ticket_id))
                if channel:
                    return await interaction.response.send_message(
                        f"❌ Vous avez déjà un ticket ouvert: {channel.mention}",
                        ephemeral=True)

        await interaction.response.defer(ephemeral=True)

        ticket_name = f"ticket-{interaction.user.name}-{len(self.tickets) + 1}"

        overwrites = {
            interaction.guild.default_role:
            discord.PermissionOverwrite(view_channel=False),
            interaction.user:
            discord.PermissionOverwrite(view_channel=True, send_messages=True),
            interaction.guild.me:
            discord.PermissionOverwrite(view_channel=True, send_messages=True)
        }

        for role in interaction.guild.roles:
            if role.permissions.administrator or role.permissions.manage_guild:
                overwrites[role] = discord.PermissionOverwrite(
                    view_channel=True, send_messages=True)

        try:
            ticket_channel = await category.create_text_channel(
                name=ticket_name, overwrites=overwrites)
        except discord.Forbidden:
            return await interaction.followup.send(
                "❌ Je n'ai pas les permissions pour créer un canal.",
                ephemeral=True)
        except Exception as e:
            return await interaction.followup.send(f"❌ Erreur: {e}",
                                                   ephemeral=True)

        self.tickets[str(ticket_channel.id)] = {
            'author': interaction.user.id,
            'subject': sujet,
            'created_at': datetime.now().isoformat(),
            'claimed_by': None
        }

        embed = discord.Embed(
            title=f"🎫 Ticket: {sujet}",
            description=
            f"Bienvenue {interaction.user.mention} !\n\nUn membre du staff va vous répondre bientôt.\n\n**Sujet:** {sujet}\n\nUtilisez `/close` pour fermer ce ticket.",
            color=discord.Color.blue(),
            timestamp=datetime.now())
        embed.set_footer(
            text=f"Ticket créé par {interaction.user.display_name}",
            icon_url=interaction.user.display_avatar.url)

        await ticket_channel.send(embed=embed)
        await interaction.followup.send(
            f"✅ Ticket créé: {ticket_channel.mention}", ephemeral=True)

        if self.config.get('ticket_log_channel'):
            log_channel = interaction.guild.get_channel(
                int(self.config['ticket_log_channel']))
            if log_channel:
                log_embed = discord.Embed(
                    title="📝 Nouveau ticket créé",
                    description=
                    f"**Créateur:** {interaction.user.mention}\n**Sujet:** {sujet}\n**Canal:** {ticket_channel.mention}",
                    color=discord.Color.green(),
                    timestamp=datetime.now())
                await log_channel.send(embed=log_embed)

    @app_commands.command(name='claim',
                          description='Prendre en charge un ticket')
    @app_commands.checks.has_permissions(kick_members=True)
    async def claim_ticket(self, interaction: discord.Interaction):
        ticket_id = str(interaction.channel.id)
        if ticket_id not in self.tickets:
            return await interaction.response.send_message(
                "❌ Cette commande ne fonctionne que dans un ticket.",
                ephemeral=True)

        if self.tickets[ticket_id]['claimed_by']:
            claimer = interaction.guild.get_member(
                self.tickets[ticket_id]['claimed_by'])
            return await interaction.response.send_message(
                f"❌ Ce ticket est déjà pris en charge par {claimer.mention if claimer else 'Inconnu'}",
                ephemeral=True)

        self.tickets[ticket_id]['claimed_by'] = interaction.user.id

        embed = discord.Embed(
            title="✅ Ticket pris en charge",
            description=f"{interaction.user.mention} s'occupe de ce ticket.",
            color=discord.Color.green(),
            timestamp=datetime.now())
        await interaction.response.send_message(embed=embed)

    @app_commands.command(name='unclaim', description='Libérer un ticket')
    @app_commands.checks.has_permissions(kick_members=True)
    async def unclaim_ticket(self, interaction: discord.Interaction):
        ticket_id = str(interaction.channel.id)
        if ticket_id not in self.tickets:
            return await interaction.response.send_message(
                "❌ Cette commande ne fonctionne que dans un ticket.",
                ephemeral=True)

        if not self.tickets[ticket_id]['claimed_by']:
            return await interaction.response.send_message(
                "❌ Ce ticket n'est pris en charge par personne.",
                ephemeral=True)

        if self.tickets[ticket_id][
                'claimed_by'] != interaction.user.id and not interaction.user.guild_permissions.administrator:
            return await interaction.response.send_message(
                "❌ Vous ne pouvez pas libérer ce ticket (vous ne l'avez pas claim).",
                ephemeral=True)

        self.tickets[ticket_id]['claimed_by'] = None

        embed = discord.Embed(
            title="🔓 Ticket libéré",
            description=f"{interaction.user.mention} a libéré ce ticket.",
            color=discord.Color.orange(),
            timestamp=datetime.now())
        await interaction.response.send_message(embed=embed)

    @app_commands.command(name='close', description='Fermer un ticket')
    @app_commands.describe(raison='Raison de la fermeture')
    async def close_ticket(self,
                           interaction: discord.Interaction,
                           raison: str = "Aucune raison fournie"):
        ticket_id = str(interaction.channel.id)
        if ticket_id not in self.tickets:
            return await interaction.response.send_message(
                "❌ Cette commande ne fonctionne que dans un ticket.",
                ephemeral=True)

        ticket_data = self.tickets[ticket_id]
        author = interaction.guild.get_member(ticket_data['author'])

        if interaction.user.id != ticket_data[
                'author'] and not interaction.user.guild_permissions.kick_members:
            return await interaction.response.send_message(
                "❌ Seul le créateur du ticket ou le staff peut le fermer.",
                ephemeral=True)

        await interaction.response.defer()

        # Génération du transcript
        if self.config.get('ticket_log_channel'):
            log_channel = interaction.guild.get_channel(
                int(self.config['ticket_log_channel']))
            if log_channel:
                messages = []
                async for message in interaction.channel.history(
                        limit=200, oldest_first=True):
                    timestamp = message.created_at.strftime('%Y-%m-%d %H:%M')
                    content = message.content if message.content else "[Aucun contenu texte]"
                    messages.append(
                        f"[{timestamp}] {message.author.display_name}: {content}"
                    )

                transcript = "\n".join(messages)

                log_embed = discord.Embed(
                    title="🗑️ Ticket fermé",
                    description=
                    f"**Créateur:** {author.mention if author else 'Inconnu'}\n**Sujet:** {ticket_data['subject']}\n**Fermé par:** {interaction.user.mention}\n**Raison:** {raison}",
                    color=discord.Color.red(),
                    timestamp=datetime.now())

                transcript_bytes = BytesIO(transcript.encode('utf-8'))
                file = discord.File(
                    fp=transcript_bytes,
                    filename=f"ticket-{interaction.channel.name}.txt")

                try:
                    await log_channel.send(embed=log_embed, file=file)
                except Exception as e:
                    print(f"Erreur lors de l'envoi du log: {e}")

        await interaction.followup.send(
            f"🗑️ Ticket fermé par {interaction.user.mention}. Raison: {raison}\nSuppression dans 5 secondes..."
        )

        del self.tickets[ticket_id]

        await asyncio.sleep(5)
        try:
            await interaction.channel.delete(reason=f"Ticket fermé: {raison}")
        except discord.Forbidden:
            await interaction.followup.send(
                "❌ Je n'ai pas les permissions pour supprimer ce canal.")

    @app_commands.command(name='addtoticket',
                          description='Ajouter quelqu\'un au ticket')
    @app_commands.describe(membre='Le membre à ajouter')
    @app_commands.checks.has_permissions(kick_members=True)
    async def add_to_ticket(self, interaction: discord.Interaction,
                            membre: discord.Member):
        ticket_id = str(interaction.channel.id)
        if ticket_id not in self.tickets:
            return await interaction.response.send_message(
                "❌ Cette commande ne fonctionne que dans un ticket.",
                ephemeral=True)

        await interaction.channel.set_permissions(membre,
                                                  view_channel=True,
                                                  send_messages=True)
        await interaction.response.send_message(
            f"✅ {membre.mention} a été ajouté au ticket.")

    @app_commands.command(name='removefromticket',
                          description='Retirer quelqu\'un du ticket')
    @app_commands.describe(membre='Le membre à retirer')
    @app_commands.checks.has_permissions(kick_members=True)
    async def remove_from_ticket(self, interaction: discord.Interaction,
                                 membre: discord.Member):
        ticket_id = str(interaction.channel.id)
        if ticket_id not in self.tickets:
            return await interaction.response.send_message(
                "❌ Cette commande ne fonctionne que dans un ticket.",
                ephemeral=True)

        ticket_data = self.tickets[ticket_id]
        if membre.id == ticket_data['author']:
            return await interaction.response.send_message(
                "❌ Vous ne pouvez pas retirer le créateur du ticket.",
                ephemeral=True)

        await interaction.channel.set_permissions(membre, overwrite=None)
        await interaction.response.send_message(
            f"✅ {membre.mention} a été retiré du ticket.")


async def setup(bot):
    await bot.add_cog(TicketsSlash(bot, {}, {}))
