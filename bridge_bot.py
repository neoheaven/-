import discord
import os

# 환경변수에서 값 불러오기 (Railway에서 설정)
BOT_TOKEN = os.environ.get("BOT_TOKEN")
CHANNEL_1_ID = int(os.environ.get("CHANNEL_1_ID"))
CHANNEL_2_ID = int(os.environ.get("CHANNEL_2_ID"))

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f"✅ 봇 로그인 완료: {client.user}")
    print(f"브릿지 채널1 ID: {CHANNEL_1_ID}")
    print(f"브릿지 채널2 ID: {CHANNEL_2_ID}")

@client.event
async def on_message(message):
    # 봇 자신의 메시지는 무시 (무한루프 방지)
    if message.author.bot:
        return

    # 테스트1 채널 → 테스트2 채널로 전송
    if message.channel.id == CHANNEL_1_ID:
        target = client.get_channel(CHANNEL_2_ID)
        if target:
            await target.send(f"**[테스트1] {message.author.display_name}**: {message.content}")

    # 테스트2 채널 → 테스트1 채널로 전송
    elif message.channel.id == CHANNEL_2_ID:
        target = client.get_channel(CHANNEL_1_ID)
        if target:
            await target.send(f"**[테스트2] {message.author.display_name}**: {message.content}")

client.run(BOT_TOKEN)
