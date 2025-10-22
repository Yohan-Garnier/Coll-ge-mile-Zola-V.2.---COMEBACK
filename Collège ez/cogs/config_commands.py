import discord
from discord.ext import commands
import json

class ConfigCommands(commands.Cog):
    def __init__(self, bot, config):
        self.bot = bot
        self.config = config
    
    def save_config(self):
        with open('config.json', 'w', encoding='utf-8') as f:
            json.dump(self.config, f, indent=4, ensure_ascii=False)
    
    @commands.command(name='setwelcome')
    @commands.has_permissions(administrator=True)
    async def set_welcome(self, ctx, channel: discord.TextChannel):
        self.config['welcome_channel'] = str(channel.id)
        self.save_config()
        await ctx.send(f"✅ Canal de bienvenue défini sur {channel.mention}")
    
    @commands.command(name='setgoodbye')
    @commands.has_permissions(administrator=True)
    async def set_goodbye(self, ctx, channel: discord.TextChannel):
        self.config['goodbye_channel'] = str(channel.id)
        self.save_config()
        await ctx.send(f"✅ Canal d'au revoir défini sur {channel.mention}")
    
    @commands.command(name='setlog')
    @commands.has_permissions(administrator=True)
    async def set_log(self, ctx, channel: discord.TextChannel):
        self.config['log_channel'] = str(channel.id)
        self.save_config()
        await ctx.send(f"✅ Canal de logs défini sur {channel.mention}")
    
    @commands.command(name='setticketcategory')
    @commands.has_permissions(administrator=True)
    async def set_ticket_category(self, ctx, category_id: int):
        category = ctx.guild.get_channel(category_id)
        if not category or not isinstance(category, discord.CategoryChannel):
            return await ctx.send("❌ Catégorie invalide.")
        self.config['ticket_category'] = str(category_id)
        self.save_config()
        await ctx.send(f"✅ Catégorie de tickets définie sur {category.name}")
    
    @commands.command(name='setticketlog')
    @commands.has_permissions(administrator=True)
    async def set_ticket_log(self, ctx, channel: discord.TextChannel):
        self.config['ticket_log_channel'] = str(channel.id)
        self.save_config()
        await ctx.send(f"✅ Canal de logs de tickets défini sur {channel.mention}")
    
    @commands.command(name='setwelcomemsg')
    @commands.has_permissions(administrator=True)
    async def set_welcome_message(self, ctx, *, message: str):
        self.config['welcome_message'] = message
        self.save_config()
        await ctx.send(f"✅ Message de bienvenue défini:\n{message}\n\n*Variables: {{user}}, {{server}}, {{count}}*")
    
    @commands.command(name='setgoodbyemsg')
    @commands.has_permissions(administrator=True)
    async def set_goodbye_message(self, ctx, *, message: str):
        self.config['goodbye_message'] = message
        self.save_config()
        await ctx.send(f"✅ Message d'au revoir défini:\n{message}\n\n*Variables: {{user}}, {{server}}, {{count}}*")
    
    @commands.command(name='addword')
    @commands.has_permissions(administrator=True)
    async def add_banned_word(self, ctx, *, word: str):
        if word not in self.config['banned_words']:
            self.config['banned_words'].append(word)
            self.save_config()
            await ctx.send(f"✅ Mot interdit ajouté: ||{word}||")
        else:
            await ctx.send(f"❌ Ce mot est déjà dans la liste.")
    
    @commands.command(name='removeword')
    @commands.has_permissions(administrator=True)
    async def remove_banned_word(self, ctx, *, word: str):
        if word in self.config['banned_words']:
            self.config['banned_words'].remove(word)
            self.save_config()
            await ctx.send(f"✅ Mot retiré de la liste: ||{word}||")
        else:
            await ctx.send(f"❌ Ce mot n'est pas dans la liste.")
    
    @commands.command(name='listwords')
    @commands.has_permissions(administrator=True)
    async def list_banned_words(self, ctx):
        if not self.config['banned_words']:
            return await ctx.send("📝 Aucun mot interdit configuré.")
        
        words = ', '.join([f"||{w}||" for w in self.config['banned_words']])
        embed = discord.Embed(
            title="📝 Mots interdits",
            description=words,
            color=discord.Color.orange()
        )
        await ctx.send(embed=embed)
    
    @commands.command(name='adddomain')
    @commands.has_permissions(administrator=True)
    async def add_banned_domain(self, ctx, domain: str):
        if domain not in self.config['banned_domains']:
            self.config['banned_domains'].append(domain)
            self.save_config()
            await ctx.send(f"✅ Domaine banni ajouté: {domain}")
        else:
            await ctx.send(f"❌ Ce domaine est déjà dans la liste.")
    
    @commands.command(name='removedomain')
    @commands.has_permissions(administrator=True)
    async def remove_banned_domain(self, ctx, domain: str):
        if domain in self.config['banned_domains']:
            self.config['banned_domains'].remove(domain)
            self.save_config()
            await ctx.send(f"✅ Domaine retiré: {domain}")
        else:
            await ctx.send(f"❌ Ce domaine n'est pas dans la liste.")
    
    @commands.command(name='blacklist')
    @commands.has_permissions(administrator=True)
    async def blacklist_user(self, ctx, user: discord.User):
        if user.id not in self.config['blacklisted_users']:
            self.config['blacklisted_users'].append(user.id)
            self.save_config()
            await ctx.send(f"✅ Utilisateur blacklisté: {user.mention}")
        else:
            await ctx.send(f"❌ Cet utilisateur est déjà blacklisté.")
    
    @commands.command(name='unblacklist')
    @commands.has_permissions(administrator=True)
    async def unblacklist_user(self, ctx, user_id: int):
        if user_id in self.config['blacklisted_users']:
            self.config['blacklisted_users'].remove(user_id)
            self.save_config()
            await ctx.send(f"✅ Utilisateur retiré de la blacklist.")
        else:
            await ctx.send(f"❌ Cet utilisateur n'est pas blacklisté.")
    
    @commands.command(name='config')
    @commands.has_permissions(administrator=True)
    async def show_config(self, ctx):
        embed = discord.Embed(
            title="⚙️ Configuration du bot",
            color=discord.Color.blue()
        )
        
        welcome_ch = ctx.guild.get_channel(int(self.config['welcome_channel'])) if self.config.get('welcome_channel') else None
        goodbye_ch = ctx.guild.get_channel(int(self.config['goodbye_channel'])) if self.config.get('goodbye_channel') else None
        log_ch = ctx.guild.get_channel(int(self.config['log_channel'])) if self.config.get('log_channel') else None
        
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
        
        await ctx.send(embed=embed)
    
    @commands.command(name='help')
    async def help_command(self, ctx):
        embed = discord.Embed(
            title="📚 Commandes du bot de modération",
            description="Préfixe: `!`",
            color=discord.Color.purple()
        )
        
        embed.add_field(
            name="🛡️ Modération",
            value="```!kick @user [raison]\n!ban @user [raison]\n!unban <user_id> [raison]\n!mute @user [minutes] [raison]\n!unmute @user\n!warn @user [raison]\n!warnings @user\n!clearwarns @user\n!clear <nombre>```",
            inline=False
        )
        
        embed.add_field(
            name="🎫 Tickets",
            value="```!ticket [sujet]\n!claim\n!unclaim\n!close [raison]\n!addtoticket @user\n!removefromticket @user```",
            inline=False
        )
        
        embed.add_field(
            name="⚙️ Configuration (Admin)",
            value="```!setwelcome #channel\n!setgoodbye #channel\n!setlog #channel\n!setticketcategory <ID>\n!setwelcomemsg <message>\n!addword <mot>\n!removeword <mot>\n!listwords\n!blacklist @user\n!config```",
            inline=False
        )
        
        embed.add_field(
            name="🚨 Anti-raid",
            value="```!lockdown\n!unlockdown```",
            inline=False
        )
        
        embed.set_footer(text="Bot de modération pour school RP")
        
        await ctx.send(embed=embed)
