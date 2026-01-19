import os
import discord
from discord.ext import commands
import asyncio

print("🤖 BOT IS STARTING...")
print(f"Token exists: {bool(os.environ.get('DISCORD_BOT_TOKEN'))}")

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"✅ Bot is online as {bot.user}")
    print(f"✅ Ping: {round(bot.latency * 1000)}ms")
    await bot.change_presence(activity=discord.Activity(
        type=discord.ActivityType.watching,
        name="for !help"
    ))

@bot.command()
async def ping(ctx):
    await ctx.send(f"🏓 Pong! {round(bot.latency * 1000)}ms")

@bot.command()
async def test(ctx):
    await ctx.send("✅ Bot is working!")

if __name__ == "__main__":
    token = os.environ.get("DISCORD_BOT_TOKEN")
    if not token:
        print("❌ ERROR: No DISCORD_BOT_TOKEN found in environment!")
        print("Add it in Railway → Service → Variables")
        exit(1)
    
    print("🚀 Starting bot...")
    try:
        bot.run(token)
    except Exception as e:
        print(f"❌ Bot crashed: {e}")
