import discord
from discord.ext import commands
from datetime import datetime

class Welcome(commands.Cog):
    def __init__(self, bot, config):
        self.bot = bot
        self.config = config
    
    @commands.Cog.listener()
    async def on_member_join(self, member):
        if not self.config.get('welcome_channel'):
            return
        
        channel = member.guild.get_channel(int(self.config['welcome_channel']))
        if not channel:
            return
        
        message = self.config.get('welcome_message', 'Bienvenue {user} sur le serveur {server} ! 🎓')
        message = message.replace('{user}', member.mention)
        message = message.replace('{server}', member.guild.name)
        message = message.replace('{count}', str(member.guild.member_count))
        
        embed = discord.Embed(
            title="👋 Nouveau membre !",
            description=message,
            color=discord.Color.green(),
            timestamp=datetime.now()
        )
        embed.set_thumbnail(url=member.display_avatar.url)
        embed.set_footer(text=f"Membre #{member.guild.member_count}")
        
        await channel.send(embed=embed)
    
    @commands.Cog.listener()
    async def on_member_remove(self, member):
        if not self.config.get('goodbye_channel'):
            return
        
        channel = member.guild.get_channel(int(self.config['goodbye_channel']))
        if not channel:
            return
        
        message = self.config.get('goodbye_message', 'Au revoir {user}, bonne continuation ! 👋')
        message = message.replace('{user}', str(member))
        message = message.replace('{server}', member.guild.name)
        message = message.replace('{count}', str(member.guild.member_count))
        
        embed = discord.Embed(
            title="👋 Membre parti",
            description=message,
            color=discord.Color.red(),
            timestamp=datetime.now()
        )
        embed.set_thumbnail(url=member.display_avatar.url)
        embed.set_footer(text=f"Il reste {member.guild.member_count} membres")
        
        await channel.send(embed=embed)
