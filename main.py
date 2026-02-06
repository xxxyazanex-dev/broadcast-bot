import os
import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print("Bot is online")

@bot.command()
@commands.has_permissions(administrator=True)
async def bc(ctx, *, message):
    for channel in ctx.guild.text_channels:
        try:
            await channel.send(message)
        except:
            pass
    await ctx.send("✅ تم إرسال البرودكاست")

bot.run(os.getenv("TOKEN"))