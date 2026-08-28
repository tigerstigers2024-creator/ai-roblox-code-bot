#!/usr/bin/env python3
"""
AI Roblox Code Bot - Main entry point
"""

import os
import discord
from discord.ext import commands
from dotenv import load_dotenv
from config import DISCORD_TOKEN, DISCORD_PREFIX, BOT_NAME

# Load environment variables
load_dotenv()

# Create bot instance
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix=DISCORD_PREFIX, intents=intents)

@bot.event
async def on_ready():
    print(f"✅ {BOT_NAME} is online!")
    print(f"Logged in as {bot.user}")
    print(f"Prefix: {DISCORD_PREFIX}")

@bot.command(name="ping")
async def ping(ctx):
    """Check bot latency"""
    await ctx.send(f"🏓 Pong! Latency: {bot.latency * 1000:.2f}ms")

@bot.command(name="generate")
async def generate(ctx, *, description):
    """Generate Roblox Lua script from description"""
    await ctx.send(f"🤖 Generating script for: {description}\n(Feature coming soon!)")

@bot.command(name="review")
async def review(ctx):
    """Review Roblox Lua script"""
    await ctx.send("🔍 Script review feature coming soon!")

@bot.command(name="help")
async def help_command(ctx):
    """Show available commands"""
    embed = discord.Embed(
        title=f"{BOT_NAME} - Commands",
        description="Available commands for the AI Roblox Code Bot",
        color=discord.Color.blue()
    )
    embed.add_field(name="!ping", value="Check bot latency", inline=False)
    embed.add_field(name="!generate <description>", value="Generate Roblox script", inline=False)
    embed.add_field(name="!review", value="Review Roblox script", inline=False)
    embed.add_field(name="!help", value="Show this message", inline=False)
    await ctx.send(embed=embed)

def main():
    """Main function to run the bot"""
    token = os.getenv("DISCORD_TOKEN")
    if not token:
        print("❌ Error: DISCORD_TOKEN not found in .env file")
        return
    
    print("🚀 Starting AI Roblox Code Bot...")
    bot.run(token)

if __name__ == "__main__":
    main()
