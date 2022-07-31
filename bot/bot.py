import discord
from discord.ext import commands
import random

TOKEN = 'REDACTED_DISCORD_TOKEN'

bot = commands.Bot(command_prefix='$')

@bot.event
async def on_ready():
    print(f'Logged in as {bot.user} (ID: {bot.user.id})')
    print('------')

@bot.command()
async def test(ctx):
    await ctx.send('Message receieved')

@bot.command()
async def role(ctx):

    message = await ctx.send("Role Selector")

    reaction_X = '❌'

    await message.add_reaction(reaction_X)

bot.run(TOKEN)
