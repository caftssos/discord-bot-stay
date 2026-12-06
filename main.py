
import os
import discord
from discord.ext import commands

TOKEN = os.getenv("DISCORD_TOKEN")
GUILD_ID = int(os.getenv("GUILD_ID"))
CHANNEL_ID = int(os.getenv("CHANNEL_ID"))

class StayBot(commands.Bot):
    async def setup_hook(self):
        self.voice_task = self.loop.create_task(self.keep_connected())

    async def keep_connected(self):
        await self.wait_until_ready()

        while not self.is_closed():
            try:
                channel = self.get_channel(CHANNEL_ID)

                if channel is None:
                    channel = await self.fetch_channel(CHANNEL_ID)

                guild = self.get_guild(GUILD_ID)

                if guild is None:
                    guild = await self.fetch_guild(GUILD_ID)

                voice = guild.voice_client

                if voice is None or not voice.is_connected():
                    await channel.connect(reconnect=True)

            except Exception as error:
                print("Connection issue:", error)

            await discord.utils.sleep_until(
                discord.utils.utcnow() + discord.timedelta(seconds=30)
            )

intents = discord.Intents.default()
bot = StayBot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Connected as {bot.user}")

bot.run(TOKEN)
