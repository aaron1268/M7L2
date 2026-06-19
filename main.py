import discord
from discord.ext import commands
import random
from model import get_class

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'{bot.user} olarak giriş yaptık')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Merhaba! Ben {bot.user}, bir Discord sohbet botuyum!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("heh" * count_heh)

@bot.group()
async def cool(ctx):
    """Says if a user is cool.

    In reality this just checks if a subcommand is being invoked.
    """
    if ctx.invoked_subcommand is None:
        await ctx.send(f'No, {ctx.subcommand_passed} is not cool')


@cool.command(name='bot')
async def _bot(ctx):
    """Is the bot cool?"""
    await ctx.send('Yes, the bot is cool.')

@bot.command()
async def joined(ctx, member: discord.Member):
    """Says when a member joined."""
    await ctx.send(f'{member.name} joined {discord.utils.format_dt(member.joined_at)}')

@bot.command()
async def calc(ctx, left: int, right: int, op):
    """Adds two numbers together."""
    answer = 0
    if op == "add": answer = (left + right)
    elif op == "sub": answer = (left - right)
    elif op == "mult": answer = (left * right)
    elif op == "div": answer = (left / right)
    else: answer = "bad operator"
    await ctx.send(answer)

@bot.command()
async def check(ctx):
    if ctx.message.attachments:
        for attachment in ctx.message.attachments:
            file_name = attachment.filename
            file_url = attachment.url
            if not attachment.content_type or not attachment.content_type.startswith("image/"):
                await ctx.send(f"`{attachment.filename}` bir image degil!.")
            else:
                await attachment.save(f"./{attachment.filename}")
                await ctx.send(get_class(model_path="keras_model.h5", labels_path="labels.txt", image_path=f"./{attachment.filename}")) 
    else:
        await ctx.send("Dosya göndermeyi unuttun!!")    














bot.run("")