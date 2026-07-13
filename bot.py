import os
import discord
from discord import app_commands

TOKEN = os.getenv("MTUyNjE5MjM4ODgyODMwMzM2MQ.GD56Oc.WOTYy3A51u2hGWYOiIPLPPAzW9lAUJ3Eoo4r9g")

intents = discord.Intents.default()
intents.message_content = True

class MyBot(discord.Client):
    def __init__(self):
        super().__init__(intents=intents)
        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self):
        await self.tree.sync()
        print("Slash commands synced!")

bot = MyBot()

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")
    
@bot.event
async def on_member_join(member):
    channel = member.guild.system_channel

    if channel is None:
        return

    embed = discord.Embed(
        title="👋 Welcome to 𝕻𝖍𝖆𝖓𝖙𝖒 𝕰𝖑𝖎𝖙𝖊 𝕿𝖆𝖓𝖉𝖊𝖒𝖘",
        description=(
            f"Welcome {member.mention}!\n\n"
            "🚗 Read the server rules.\n"
            "💜 Introduce yourself.\n"
            "🏁 Join our drift events.\n"
            "🎉 Have fun and enjoy your stay!\n\n"
            f"You are member **#{member.guild.member_count}**."
        ),
        color=discord.Color.purple()
    )

    if member.guild.icon:
        embed.set_thumbnail(url=member.guild.icon.url)

    embed.set_footer(text="Phantom Elite Tandems • Drive Together")

    await channel.send(embed=embed)

@bot.tree.command(name="ping", description="Check if the bot is online.")
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message("🏓 Pong!")

@bot.tree.command(name="hello", description="Say hello.")
async def hello(interaction: discord.Interaction):
    await interaction.response.send_message(f"Hello {interaction.user.mention}! 👋")

bot.run(TOKEN)