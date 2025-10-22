import discord
from discord import app_commands
from discord.ext import commands
import json
import os
import discord
os.environ["DISCORD_BOT_TOKEN"] = "MTQyODA4NDgzMDQ4NjI3MDA3Mw.GRvFXX.qjaG2ZKer2rrKWpIEo5Y8w5Y6lOA0EEnHXC2S8"
from datetime import datetime, timedelta
import asyncio
from collections import defaultdict


intents = discord.Intents.all()
bot = commands.Bot(command_prefix='/', intents=intents, help_command=None)

config = {}
warnings = defaultdict(list)
user_messages = defaultdict(list)
join_times = []
tickets = {}


def load_config():
    global config
    if os.path.exists('config.json'):
        with open('config.json', 'r', encoding='utf-8') as f:
            config = json.load(f)
    else:
        config = {
            'banned_words': [],
            'banned_domains': [],
            'blacklisted_users': [],
            'anti_raid': {
                'enabled': True,
                'max_joins_per_minute': 5,
                'lockdown_duration': 300
            },
            'auto_mod': {
                'spam_threshold': 5,
                'spam_interval': 5,
                'max_mentions': 5,
                'block_invites': True
            },
            'warnings': {
                'warn_threshold_kick': 3,
                'warn_threshold_ban': 5
            },
            'welcome_channel': None,
            'goodbye_channel': None,
            'log_channel': None,
            'welcome_message': 'Bienvenue {user} sur le serveur {server} ! 🎓',
            'goodbye_message': 'Au revoir {user}, bonne continuation ! 👋',
            'ticket_category': None,
            'ticket_log_channel': None,
            'ticket_panel_channel': None
        }
        save_config()


def save_config():
    with open('config.json', 'w', encoding='utf-8') as f:
        json.dump(config, f, indent=4, ensure_ascii=False)


def load_tickets():
    global tickets
    if os.path.exists('tickets.json'):
        with open('tickets.json', 'r', encoding='utf-8') as f:
            tickets = json.load(f)
    else:
        tickets = {}


def save_tickets():
    with open('tickets.json', 'w', encoding='utf-8') as f:
        json.dump(tickets, f, indent=4, ensure_ascii=False)


def load_warnings():
    global warnings
    if os.path.exists('warnings.json'):
        with open('warnings.json', 'r', encoding='utf-8') as f:
            data = json.load(f)
            warnings = defaultdict(list, data)
    else:
        warnings = defaultdict(list)


def save_warnings():
    with open('warnings.json', 'w', encoding='utf-8') as f:
        json.dump(dict(warnings), f, indent=4, ensure_ascii=False)


@bot.event
async def on_ready():
    load_config()
    load_tickets()
    load_warnings()

    if bot.user:
        print(f'✅ Bot connecté en tant que {bot.user.name}')
        print(f'ID: {bot.user.id}')
    print('------')
    await bot.change_presence(activity=discord.Game(
        name="Collège Émile Zola V.2. - /aide"))

    from cogs import moderation_slash, antiraid, automod, tickets_slash, welcome, config_slash

    await bot.add_cog(moderation_slash.ModerationSlash(bot, config, warnings))
    await bot.add_cog(antiraid.AntiRaid(bot, config, join_times))
    await bot.add_cog(automod.AutoMod(bot, config, user_messages))
    await bot.add_cog(tickets_slash.TicketsSlash(bot, config, tickets))
    await bot.add_cog(welcome.Welcome(bot, config))
    await bot.add_cog(config_slash.ConfigSlash(bot, config))

    try:
        synced = await bot.tree.sync()
        print(f"✅ {len(synced)} slash commands synchronisées avec Discord")
    except Exception as e:
        print(f"❌ Erreur de synchronisation: {e}")

    print("✅ Tous les modules chargés avec succès!")

    # Sauvegarde automatique toutes les 5 minutes
    bot.loop.create_task(auto_save())


async def auto_save():
    """Sauvegarde automatique des données toutes les 5 minutes"""
    await bot.wait_until_ready()
    while not bot.is_closed():
        await asyncio.sleep(300)  # 5 minutes
        save_config()
        save_tickets()
        save_warnings()
        print("💾 Sauvegarde automatique effectuée")


@bot.event
async def on_command_error(ctx, error):
    """Gestion des erreurs globales"""
    if isinstance(error, commands.CommandNotFound):
        return
    elif isinstance(error, commands.MissingPermissions):
        await ctx.send("❌ Vous n'avez pas les permissions nécessaires.")
    elif isinstance(error, commands.MissingRequiredArgument):
        await ctx.send(f"❌ Argument manquant: {error.param.name}")
    else:
        print(f"Erreur: {error}")


# Sauvegarde avant la fermeture du bot
@bot.event
async def on_disconnect():
    save_config()
    save_tickets()
    save_warnings()
    print("💾 Données sauvegardées avant déconnexion")


TOKEN = os.environ.get('DISCORD_BOT_TOKEN')
if TOKEN:
    try:
        bot.run(TOKEN)
    except discord.errors.PrivilegedIntentsRequired:
        print("\n" + "=" * 70)
        print("❌ ERREUR: Privileged Intents non activés!")
        print("=" * 70)
        print("\n📋 INSTRUCTIONS:")
        print("1. Allez sur https://discord.com/developers/applications")
        print("2. Sélectionnez votre application bot")
        print("3. Allez dans l'onglet 'Bot' (à gauche)")
        print("4. Descendez jusqu'à 'Privileged Gateway Intents'")
        print("5. Activez ces 3 options:")
        print("   ✅ PRESENCE INTENT")
        print("   ✅ SERVER MEMBERS INTENT")
        print("   ✅ MESSAGE CONTENT INTENT")
        print("6. Cliquez sur 'Save Changes'")
        print("7. Relancez le bot")
        print("\n" + "=" * 70 + "\n")
    except KeyboardInterrupt:
        print("\n🛑 Arrêt du bot...")
        save_config()
        save_tickets()
        save_warnings()
        print("💾 Données sauvegardées")
else:
    print(
        "❌ Erreur: DISCORD_BOT_TOKEN non trouvé dans les variables d'environnement"
    )
