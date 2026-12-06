
import os
import asyncio
import discord

TOKEN = os.getenv("DISCORD_TOKEN")
GUILD_ID = int(os.getenv("GUILD_ID", "0"))
CHANNEL_ID = int(os.getenv("CHANNEL_ID", "0"))

class StayBot(discord.Client):
    async def setup_hook(self):
        self.keep_alive_task = asyncio.create_task(
            self.keep_connected()
        )

    async def keep_connected(self):
        await self.wait_until_ready()

        while not self.is_closed():
            try:
                guild = self.get_guild(GUILD_ID)

                if guild is None:
                    guild = await self.fetch_guild(GUILD_ID)

                channel = guild.get_channel(CHANNEL_ID)

                if channel is None:
                    channel = await self.fetch_channel(CHANNEL_ID)

                if not isinstance(channel, discord.VoiceChannel):
                    print("Kit-Corner is not a voice channel!")
                    await asyncio.sleep(60)
                    continue

                voice = guild.voice_client

                if voice is None or not voice.is_connected():
                    print("Joining Kit-Corner...")
                    await channel.connect(reconnect=True)
                    print("Connected to Kit-Corner!")

            except Exception as error:
                print("Connection problem:", error)

            await asyncio.sleep(30)

intents = discord.Intents.default()

bot = StayBot(intents=intents)

@bot.event
async def on_ready():
    print(f"Bot online: {bot.user}")

if not TOKEN:
    raise ValueError("Missing DISCORD_TOKEN!")

bot.run(TOKEN)
