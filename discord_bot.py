import discord
from discord.ext import commands
import json
import os

TOKEN = os.environ["DISCORD_TOKEN"]
intents = discord.Intents.default()
intents.members = True

bot = commands.Bot(
    command_prefix="!",
    intents=intents
)

COUNT_FILE = "member_count.json"


def save_member_count(guild):
    data = {
        "members": guild.member_count
    }

    with open(COUNT_FILE, "w") as file:
        json.dump(data, file)


@bot.event
async def on_ready():
    print(f"3RGE bot is online as {bot.user}")

    for guild in bot.guilds:
        print(f"{guild.name}: {guild.member_count} members")
        save_member_count(guild)


@bot.event
async def on_member_join(member):
    save_member_count(member.guild)

    print(
        f"{member.name} joined {member.guild.name}"
    )

    print(
        f"New member count: {member.guild.member_count}"
    )


@bot.event
async def on_member_remove(member):
    save_member_count(member.guild)

    print(
        f"{member.name} left {member.guild.name}"
    )

    print(
        f"New member count: {member.guild.member_count}"
    )


bot.run(TOKEN)