
import os
import discord

TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()

bot = discord.Client(intents=intents)

@bot.event
async def on_ready():
    print(f"Bot is ONLINE as {bot.user}!")

if not TOKEN:
    raise ValueError("Missing DISCORD_TOKEN!")

bot.run(TOKEN)
