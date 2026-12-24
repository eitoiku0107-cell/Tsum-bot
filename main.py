import discord
from discord import app_commands
from discord.ui import Select, View
import os
from aiohttp import web
import asyncio

intents = discord.Intents.default()
bot = discord.Client(intents=intents)
tree = app_commands.CommandTree(bot)

class MenuSelect(Select):
    def __init__(self):
        options = [
            discord.SelectOption(label="コイン指定 - ¥100", description="0〜2億枚まで指定可能", value="coin_set"),
            discord.SelectOption(label="コインMAX - ¥100", description="コインを2億枚にします", value="coin_max"),
            discord.SelectOption(label="プレイヤーレベルMAX - ¥100", description="レベルMAXにします", value="level_max"),
            discord.SelectOption(label="スコア指定 - ¥100", description="好きなスコアを指定可能", value="score_set"),
            discord.SelectOption(label="スコアMAX - ¥100", description="スコアMAXにします", value="score_max"),
            discord.SelectOption(label="ツムレベルMAX - ¥100", description="セット中のツムをレベル50", value="tsum_level_max"),
            discord.SelectOption(label="メダル指定 - ¥100", description="ストア用メダルを追加（最高2000万枚まで）", value="medal_set"),
            discord.SelectOption(label="セレクトBOX完売 - ¥100", description="300連まで", value="select_box"),
            discord.SelectOption(label="プレミアム完売 - ¥100", description="300連まで", value="premium"),
            discord.SelectOption(label="ゲストアカウント生成 - ¥100", description="新規ゲストアカウントを作成・引き継ぎコードを発行します", value="guest"),
        ]
        super().__init__(placeholder="ご希望のメニューを選択", options=options)

    async def callback(self, interaction: discord.Interaction):
        await interaction.response.send_message(f"選択: {self.values[0]}", ephemeral=True)

@tree.command(name="panel", description="代行料金表を表示")
async def panel(interaction: discord.Interaction):
    embed = discord.Embed(
        title="ツムツム代行料金表",
        description=(
            "ご希望のメニューを選択してください。\n\n"
            "**コイン指定 - ¥100**\n0〜2億枚まで指定可能\n"
            "**コインMAX - ¥100**\nコインを2億枚にします\n"
            "**プレイヤーレベルMAX - ¥100**\nレベルMAXにします\n"
            "**スコア指定 - ¥100**\n好きなスコアを指定可能\n"
            "**スコアMAX - ¥100**\nスコアMAXにします\n"
            "**ツムレベルMAX - ¥100**\nセット中のツムをレベル50\n"
            "**メダル指定 - ¥100**\nストア用メダルを追加（最高2000万枚まで）\n"
            "**セレクトBOX完売 - ¥100**\n300連まで\n"
            "**プレミアム完売 - ¥100**\n300連まで\n"
            "**ゲストアカウント生成 - ¥100**\n新規ゲストアカウントを作成・引き継ぎコードを発行します"
        ),
        color=0x3498db
    )
    view = View()
    view.add_item(MenuSelect())
    await interaction.response.send_message(embed=embed, view=view)

@bot.event
async def on_ready():
    await tree.sync()
    print(f"ログイン: {bot.user}")

async def handle(request):
    return web.Response(text="Bot is running")

async def start_web():
    app = web.Application()
    app.router.add_get("/", handle)
    runner = web.AppRunner(app)
    await runner.setup()
    port = int(os.environ.get("PORT", 8080))
    site = web.TCPSite(runner, "0.0.0.0", port)
    await site.start()

async def main():
    await start_web()
    await bot.start("ここにトークン")

asyncio.run(main())
