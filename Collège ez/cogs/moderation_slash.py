import discord
from discord import app_commands
from discord.ext import commands
from datetime import datetime, timedelta
import json

class ModerationSlash(commands.Cog):
    def __init__(self, bot, config, warnings):
        self.bot = bot
        self.config = config
        self.warnings = warnings
    
    def save_config(self):
        with open('config.json', 'w', encoding='utf-8') as f:
            json.dump(self.config, f, indent=4, ensure_ascii=False)
    
    async def log_action(self, guild, action, moderator, target, reason=None):
        if self.config.get('log_channel'):
            channel = guild.get_channel(int(self.config['log_channel']))
            if channel:
                embed = discord.Embed(
                    title=f"📋 Action de modération: {action}",
                    color=discord.Color.orange(),
                    timestamp=datetime.now()
                )
                embed.add_field(name="Modérateur", value=moderator.mention, inline=True)
                embed.add_field(name="Cible", value=target.mention if hasattr(target, 'mention') else str(target), inline=True)
                if reason:
                    embed.add_field(name="Raison", value=reason, inline=False)
                await channel.send(embed=embed)
    
    @app_commands.command(name="expulser", description="Expulser un membre du serveur")
    @app_commands.describe(membre="Le membre à expulser", raison="Raison de l'expulsion")
    async def kick(self, interaction: discord.Interaction, membre: discord.Member, raison: str = "Aucune raison fournie"):
        if not interaction.user.guild_permissions.kick_members:
            return await interaction.response.send_message("❌ Vous n'avez pas la permission d'expulser des membres.", ephemeral=True)
        
        if membre.top_role >= interaction.user.top_role:
            return await interaction.response.send_message("❌ Vous ne pouvez pas expulser ce membre (rôle supérieur ou égal)", ephemeral=True)
        
        await membre.kick(reason=raison)
        await interaction.response.send_message(f"✅ {membre.mention} a été expulsé. Raison: {raison}")
        await self.log_action(interaction.guild, "Expulsion", interaction.user, membre, raison)
    
    @app_commands.command(name="bannir", description="Bannir un membre du serveur")
    @app_commands.describe(membre="Le membre à bannir", raison="Raison du bannissement")
    async def ban(self, interaction: discord.Interaction, membre: discord.Member, raison: str = "Aucune raison fournie"):
        if not interaction.user.guild_permissions.ban_members:
            return await interaction.response.send_message("❌ Vous n'avez pas la permission de bannir des membres.", ephemeral=True)
        
        if membre.top_role >= interaction.user.top_role:
            return await interaction.response.send_message("❌ Vous ne pouvez pas bannir ce membre (rôle supérieur ou égal)", ephemeral=True)
        
        await membre.ban(reason=raison)
        await interaction.response.send_message(f"✅ {membre.mention} a été banni. Raison: {raison}")
        await self.log_action(interaction.guild, "Bannissement", interaction.user, membre, raison)
    
    @app_commands.command(name="debannir", description="Débannir un utilisateur")
    @app_commands.describe(user_id="L'ID Discord de l'utilisateur à débannir", raison="Raison du débannissement")
    async def unban(self, interaction: discord.Interaction, user_id: str, raison: str = "Aucune raison fournie"):
        if not interaction.user.guild_permissions.ban_members:
            return await interaction.response.send_message("❌ Vous n'avez pas la permission de débannir des membres.", ephemeral=True)
        
        try:
            user = await self.bot.fetch_user(int(user_id))
            await interaction.guild.unban(user, reason=raison)
            await interaction.response.send_message(f"✅ {user} a été débanni. Raison: {raison}")
            await self.log_action(interaction.guild, "Débannissement", interaction.user, user, raison)
        except:
            await interaction.response.send_message("❌ Utilisateur non trouvé ou non banni.", ephemeral=True)
    
    @app_commands.command(name="mute", description="Rendre muet un membre temporairement")
    @app_commands.describe(membre="Le membre à mute", duree="Durée en minutes", raison="Raison du mute")
    async def mute(self, interaction: discord.Interaction, membre: discord.Member, duree: int = 60, raison: str = "Aucune raison fournie"):
        if not interaction.user.guild_permissions.moderate_members:
            return await interaction.response.send_message("❌ Vous n'avez pas la permission de mute des membres.", ephemeral=True)
        
        if membre.top_role >= interaction.user.top_role:
            return await interaction.response.send_message("❌ Vous ne pouvez pas mute ce membre (rôle supérieur ou égal)", ephemeral=True)
        
        mute_duration = timedelta(minutes=duree)
        await membre.timeout(mute_duration, reason=raison)
        await interaction.response.send_message(f"✅ {membre.mention} a été mute pour {duree} minutes. Raison: {raison}")
        await self.log_action(interaction.guild, f"Mute ({duree}min)", interaction.user, membre, raison)
    
    @app_commands.command(name="unmute", description="Retirer le mute d'un membre")
    @app_commands.describe(membre="Le membre à unmute")
    async def unmute(self, interaction: discord.Interaction, membre: discord.Member):
        if not interaction.user.guild_permissions.moderate_members:
            return await interaction.response.send_message("❌ Vous n'avez pas la permission de unmute des membres.", ephemeral=True)
        
        await membre.timeout(None)
        await interaction.response.send_message(f"✅ {membre.mention} a été unmute.")
        await self.log_action(interaction.guild, "Unmute", interaction.user, membre)
    
    @app_commands.command(name="avertir", description="Donner un avertissement à un membre")
    @app_commands.describe(membre="Le membre à avertir", raison="Raison de l'avertissement")
    async def warn(self, interaction: discord.Interaction, membre: discord.Member, raison: str = "Aucune raison fournie"):
        if not interaction.user.guild_permissions.kick_members:
            return await interaction.response.send_message("❌ Vous n'avez pas la permission d'avertir des membres.", ephemeral=True)
        
        warn_data = {
            'moderator': interaction.user.id,
            'reason': raison,
            'timestamp': datetime.now().isoformat()
        }
        self.warnings[membre.id].append(warn_data)
        
        warn_count = len(self.warnings[membre.id])
        await interaction.response.send_message(f"⚠️ {membre.mention} a reçu un avertissement ({warn_count}/5). Raison: {raison}")
        await self.log_action(interaction.guild, f"Avertissement ({warn_count})", interaction.user, membre, raison)
        
        if warn_count >= self.config['warnings']['warn_threshold_ban']:
            await membre.ban(reason=f"Auto-ban: {warn_count} avertissements")
            await interaction.channel.send(f"🔨 {membre.mention} a été banni automatiquement (5+ avertissements)")
        elif warn_count >= self.config['warnings']['warn_threshold_kick']:
            await membre.kick(reason=f"Auto-kick: {warn_count} avertissements")
            await interaction.channel.send(f"👢 {membre.mention} a été expulsé automatiquement (3+ avertissements)")
    
    @app_commands.command(name="avertissements", description="Voir les avertissements d'un membre")
    @app_commands.describe(membre="Le membre dont voir les avertissements")
    async def view_warnings(self, interaction: discord.Interaction, membre: discord.Member):
        if not interaction.user.guild_permissions.kick_members:
            return await interaction.response.send_message("❌ Vous n'avez pas la permission de voir les avertissements.", ephemeral=True)
        
        warns = self.warnings.get(membre.id, [])
        if not warns:
            return await interaction.response.send_message(f"{membre.mention} n'a aucun avertissement.", ephemeral=True)
        
        embed = discord.Embed(
            title=f"Avertissements de {membre.display_name}",
            color=discord.Color.red()
        )
        for i, warn in enumerate(warns, 1):
            mod = interaction.guild.get_member(warn['moderator'])
            embed.add_field(
                name=f"Avertissement #{i}",
                value=f"**Modérateur:** {mod.mention if mod else 'Inconnu'}\n**Raison:** {warn['reason']}\n**Date:** {warn['timestamp'][:10]}",
                inline=False
            )
        await interaction.response.send_message(embed=embed, ephemeral=True)
    
    @app_commands.command(name="supprimer-avertissements", description="Supprimer tous les avertissements d'un membre")
    @app_commands.describe(membre="Le membre dont supprimer les avertissements")
    async def clear_warnings(self, interaction: discord.Interaction, membre: discord.Member):
        if not interaction.user.guild_permissions.administrator:
            return await interaction.response.send_message("❌ Seuls les administrateurs peuvent supprimer les avertissements.", ephemeral=True)
        
        if membre.id in self.warnings:
            del self.warnings[membre.id]
            await interaction.response.send_message(f"✅ Avertissements de {membre.mention} supprimés.")
        else:
            await interaction.response.send_message(f"{membre.mention} n'a aucun avertissement.", ephemeral=True)
    
    @app_commands.command(name="nettoyer", description="Supprimer plusieurs messages")
    @app_commands.describe(nombre="Nombre de messages à supprimer (max 100)")
    async def clear(self, interaction: discord.Interaction, nombre: int):
        if not interaction.user.guild_permissions.manage_messages:
            return await interaction.response.send_message("❌ Vous n'avez pas la permission de gérer les messages.", ephemeral=True)
        
        if nombre < 1 or nombre > 100:
            return await interaction.response.send_message("❌ Veuillez spécifier un nombre entre 1 et 100.", ephemeral=True)
        
        await interaction.response.defer(ephemeral=True)
        deleted = await interaction.channel.purge(limit=nombre)
        await interaction.followup.send(f"✅ {len(deleted)} messages supprimés.", ephemeral=True)
        await self.log_action(interaction.guild, f"Nettoyage ({len(deleted)} messages)", interaction.user, interaction.channel)
