import discord
from discord.ext import commands
from datetime import datetime, timedelta
import re

class AutoMod(commands.Cog):
    def __init__(self, bot, config, user_messages):
        self.bot = bot
        self.config = config
        self.user_messages = user_messages
    
    @commands.Cog.listener()
    async def on_message(self, message):
        if message.author.bot or not message.guild:
            return
        
        if message.author.guild_permissions.administrator:
            return
        
        if message.author.id in self.config.get('blacklisted_users', []):
            await message.delete()
            try:
                await message.author.send("❌ Vous êtes blacklisté sur ce serveur.")
            except:
                pass
            return
        
        content_lower = message.content.lower()
        
        for word in self.config.get('banned_words', []):
            if word.lower() in content_lower:
                await message.delete()
                await message.channel.send(f"⚠️ {message.author.mention}, ce mot est interdit !", delete_after=3)
                if self.config.get('log_channel'):
                    log_channel = message.guild.get_channel(int(self.config['log_channel']))
                    if log_channel:
                        embed = discord.Embed(
                            title="🚫 Mot interdit détecté",
                            description=f"**Utilisateur:** {message.author.mention}\n**Canal:** {message.channel.mention}\n**Mot:** ||{word}||",
                            color=discord.Color.red(),
                            timestamp=datetime.now()
                        )
                        await log_channel.send(embed=embed)
                return
        
        for domain in self.config.get('banned_domains', []):
            if domain.lower() in content_lower:
                await message.delete()
                await message.channel.send(f"⚠️ {message.author.mention}, ce lien est interdit !", delete_after=3)
                return
        
        if self.config['auto_mod']['block_invites']:
            invite_pattern = r'(discord\.gg|discordapp\.com/invite)/[a-zA-Z0-9]+'
            if re.search(invite_pattern, message.content):
                await message.delete()
                await message.channel.send(f"⚠️ {message.author.mention}, les invitations Discord sont interdites !", delete_after=3)
                return
        
        mention_count = len(message.mentions)
        if mention_count > self.config['auto_mod']['max_mentions']:
            await message.delete()
            await message.channel.send(f"⚠️ {message.author.mention}, trop de mentions ({mention_count}/{self.config['auto_mod']['max_mentions']}) !", delete_after=3)
            return
        
        now = datetime.now()
        self.user_messages[message.author.id].append(now)
        
        interval = timedelta(seconds=self.config['auto_mod']['spam_interval'])
        self.user_messages[message.author.id] = [
            t for t in self.user_messages[message.author.id] 
            if now - t < interval
        ]
        
        threshold = self.config['auto_mod']['spam_threshold']
        if len(self.user_messages[message.author.id]) >= threshold:
            try:
                await message.channel.purge(
                    limit=threshold,
                    check=lambda m: m.author.id == message.author.id
                )
                mute_duration = timedelta(minutes=5)
                await message.author.timeout(mute_duration, reason="Auto-mod: Spam détecté")
                await message.channel.send(f"⚠️ {message.author.mention} a été mute pour spam (5 minutes).", delete_after=5)
                
                if self.config.get('log_channel'):
                    log_channel = message.guild.get_channel(int(self.config['log_channel']))
                    if log_channel:
                        embed = discord.Embed(
                            title="🚫 Spam détecté",
                            description=f"**Utilisateur:** {message.author.mention}\n**Canal:** {message.channel.mention}\n**Action:** Mute 5 minutes",
                            color=discord.Color.red(),
                            timestamp=datetime.now()
                        )
                        await log_channel.send(embed=embed)
                
                self.user_messages[message.author.id] = []
            except:
                pass
