import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

current_number = 1

@bot.event
async def on_ready():
    print(f"✅ تم تشغيل البوت بنجاح باسم: {bot.user}")

@bot.event
async def on_message(message):
    global current_number
    if message.author == bot.user:
        return
    if message.channel.id == GAME_CHANNEL_ID:
        clean_content = message.content.strip()
        if clean_content.isdigit():
            user_guess = int(clean_content)
            if user_guess == current_number:
                current_number += 1
                await message.add_reaction("✅")
            else:
                await message.channel.send(f"💀 {message.author.mention} غلط بالعد! رح نرجع نبدأ من 1!")
                current_number = 1
                await message.add_reaction("❌")
    await bot.process_commands(message)

# 1️⃣ حط الـ ID تبع قناتك بالديسكورد هان (بدل الأرقام):
GAME_CHANNEL_ID =1511330805132296202

# 2️⃣ حط التوكن السري تبع البوت اللي نسخته هان بين علامات التنصيص:
bot.run("MTUxMTA0NzI2OTE4MzUyNDg4NA.GVOWc0.SeuTeYomekxqlgpA9JOdl-vmEd-XXiNSWZ5xxE")
