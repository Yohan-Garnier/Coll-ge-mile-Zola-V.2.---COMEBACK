import discord
from discord.ext import commands
from datetime import datetime, timedelta
import json

class Moderation(commands.Cog):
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
    
    @commands.command(name='kick')
    @commands.has_permissions(kick_members=True)
    async def kick(self, ctx, member: discord.Member, *, reason="Aucune raison fournie"):
        if member.top_role >= ctx.author.top_role:
            return await ctx.send("❌ Vous ne pouvez pas kick ce membre (rôle supérieur ou égal)")
        
        await member.kick(reason=reason)
        await ctx.send(f"✅ {member.mention} a été expulsé. Raison: {reason}")
        await self.log_action(ctx.guild, "Kick", ctx.author, member, reason)
    
    @commands.command(name='ban')
    @commands.has_permissions(ban_members=True)
    async def ban(self, ctx, member: discord.Member, *, reason="Aucune raison fournie"):
        if member.top_role >= ctx.author.top_role:
            return await ctx.send("❌ Vous ne pouvez pas ban ce membre (rôle supérieur ou égal)")
        
        await member.ban(reason=reason)
        await ctx.send(f"✅ {member.mention} a été banni. Raison: {reason}")
        await self.log_action(ctx.guild, "Ban", ctx.author, member, reason)
    
    @commands.command(name='unban')
    @commands.has_permissions(ban_members=True)
    async def unban(self, ctx, user_id: int, *, reason="Aucune raison fournie"):
        user = await self.bot.fetch_user(user_id)
        await ctx.guild.unban(user, reason=reason)
        await ctx.send(f"✅ {user} a été débanni. Raison: {reason}")
        await self.log_action(ctx.guild, "Unban", ctx.author, user, reason)
    
    @commands.command(name='mute')
    @commands.has_permissions(moderate_members=True)
    async def mute(self, ctx, member: discord.Member, duration: int = 60, *, reason="Aucune raison fournie"):
        if member.top_role >= ctx.author.top_role:
            return await ctx.send("❌ Vous ne pouvez pas mute ce membre (rôle supérieur ou égal)")
        
        mute_duration = timedelta(minutes=duration)
        await member.timeout(mute_duration, reason=reason)
        await ctx.send(f"✅ {member.mention} a été mute pour {duration} minutes. Raison: {reason}")
        await self.log_action(ctx.guild, f"Mute ({duration}min)", ctx.author, member, reason)
    
    @commands.command(name='unmute')
    @commands.has_permissions(moderate_members=True)
    async def unmute(self, ctx, member: discord.Member):
        await member.timeout(None)
        await ctx.send(f"✅ {member.mention} a été unmute.")
        await self.log_action(ctx.guild, "Unmute", ctx.author, member)
    
    @commands.command(name='warn')
    @commands.has_permissions(kick_members=True)
    async def warn(self, ctx, member: discord.Member, *, reason="Aucune raison fournie"):
        warn_data = {
            'moderator': ctx.author.id,
            'reason': reason,
            'timestamp': datetime.now().isoformat()
        }
        self.warnings[member.id].append(warn_data)
        
        warn_count = len(self.warnings[member.id])
        await ctx.send(f"⚠️ {member.mention} a reçu un avertissement ({warn_count}/5). Raison: {reason}")
        await self.log_action(ctx.guild, f"Warn ({warn_count})", ctx.author, member, reason)
        
        if warn_count >= self.config['warnings']['warn_threshold_ban']:
            await member.ban(reason=f"Auto-ban: {warn_count} avertissements")
            await ctx.send(f"🔨 {member.mention} a été banni automatiquement (5+ avertissements)")
        elif warn_count >= self.config['warnings']['warn_threshold_kick']:
            await member.kick(reason=f"Auto-kick: {warn_count} avertissements")
            await ctx.send(f"👢 {member.mention} a été kick automatiquement (3+ avertissements)")
    
    @commands.command(name='warnings')
    @commands.has_permissions(kick_members=True)
    async def view_warnings(self, ctx, member: discord.Member):
        warns = self.warnings.get(member.id, [])
        if not warns:
            return await ctx.send(f"{member.mention} n'a aucun avertissement.")
        
        embed = discord.Embed(
            title=f"Avertissements de {member.display_name}",
            color=discord.Color.red()
        )
        for i, warn in enumerate(warns, 1):
            mod = ctx.guild.get_member(warn['moderator'])
            embed.add_field(
                name=f"Avertissement #{i}",
                value=f"**Modérateur:** {mod.mention if mod else 'Inconnu'}\n**Raison:** {warn['reason']}\n**Date:** {warn['timestamp'][:10]}",
                inline=False
            )
        await ctx.send(embed=embed)
    
    @commands.command(name='clearwarns')
    @commands.has_permissions(administrator=True)
    async def clear_warnings(self, ctx, member: discord.Member):
        if member.id in self.warnings:
            del self.warnings[member.id]
            await ctx.send(f"✅ Avertissements de {member.mention} supprimés.")
        else:
            await ctx.send(f"{member.mention} n'a aucun avertissement.")
    
    @commands.command(name='clear')
    @commands.has_permissions(manage_messages=True)
    async def clear(self, ctx, amount: int):
        if amount < 1 or amount > 100:
            return await ctx.send("❌ Veuillez spécifier un nombre entre 1 et 100.")
        
        deleted = await ctx.channel.purge(limit=amount + 1)
        msg = await ctx.send(f"✅ {len(deleted) - 1} messages supprimés.")
        await msg.delete(delay=3)
        await self.log_action(ctx.guild, f"Clear ({len(deleted)-1} messages)", ctx.author, ctx.channel)
