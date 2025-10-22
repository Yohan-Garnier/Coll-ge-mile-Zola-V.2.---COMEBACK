import discord
from discord.ext import commands
from datetime import datetime, timedelta
import asyncio

class AntiRaid(commands.Cog):
    def __init__(self, bot, config, join_times):
        self.bot = bot
        self.config = config
        self.join_times = join_times
        self.lockdown_active = {}
    
    @commands.Cog.listener()
    async def on_member_join(self, member):
        if not self.config['anti_raid']['enabled']:
            return
        
        guild = member.guild
        now = datetime.now()
        self.join_times.append(now)
        
        self.join_times = [t for t in self.join_times if now - t < timedelta(minutes=1)]
        
        max_joins = self.config['anti_raid']['max_joins_per_minute']
        if len(self.join_times) >= max_joins:
            if guild.id not in self.lockdown_active or not self.lockdown_active[guild.id]:
                await self.activate_lockdown(guild)
    
    async def activate_lockdown(self, guild):
        self.lockdown_active[guild.id] = True
        
        for channel in guild.text_channels:
            try:
                overwrite = channel.overwrites_for(guild.default_role)
                overwrite.send_messages = False
                await channel.set_permissions(guild.default_role, overwrite=overwrite)
            except:
                pass
        
        if self.config.get('log_channel'):
            log_channel = guild.get_channel(int(self.config['log_channel']))
            if log_channel:
                embed = discord.Embed(
                    title="🚨 ANTI-RAID ACTIVÉ",
                    description=f"Détection de raid: {len(self.join_times)} membres ont rejoint en moins d'une minute.\nLe serveur est maintenant en lockdown.",
                    color=discord.Color.red(),
                    timestamp=datetime.now()
                )
                await log_channel.send(embed=embed)
        
        duration = self.config['anti_raid']['lockdown_duration']
        await asyncio.sleep(duration)
        await self.deactivate_lockdown(guild)
    
    async def deactivate_lockdown(self, guild):
        for channel in guild.text_channels:
            try:
                overwrite = channel.overwrites_for(guild.default_role)
                overwrite.send_messages = None
                await channel.set_permissions(guild.default_role, overwrite=overwrite)
            except:
                pass
        
        self.lockdown_active[guild.id] = False
        
        if self.config.get('log_channel'):
            log_channel = guild.get_channel(int(self.config['log_channel']))
            if log_channel:
                embed = discord.Embed(
                    title="✅ LOCKDOWN DÉSACTIVÉ",
                    description="Le lockdown automatique a été levé. Le serveur est de nouveau accessible.",
                    color=discord.Color.green(),
                    timestamp=datetime.now()
                )
                await log_channel.send(embed=embed)
    
    @commands.command(name='lockdown')
    @commands.has_permissions(administrator=True)
    async def manual_lockdown(self, ctx):
        await self.activate_lockdown(ctx.guild)
        await ctx.send("🔒 Lockdown manuel activé.")
    
    @commands.command(name='unlockdown')
    @commands.has_permissions(administrator=True)
    async def manual_unlockdown(self, ctx):
        await self.deactivate_lockdown(ctx.guild)
        await ctx.send("🔓 Lockdown désactivé manuellement.")
