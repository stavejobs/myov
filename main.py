"""
DisBot - Discord 机器人
Python 3.15 + discord.py

环境变量（见 .env.example）：
  DISCORD_TOKEN   Discord 机器人令牌
  COMMAND_PREFIX  命令前缀，默认 !
"""

import os
import logging

from dotenv import load_dotenv
import discord
from discord.ext import commands

# 加载环境变量
load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")
COMMAND_PREFIX = os.getenv("COMMAND_PREFIX", "!")
BOT_NAME = os.getenv("BOT_NAME", "DisBot")

# 日志配置
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger(BOT_NAME)

# 机器人意图（Intents）
intents = discord.Intents.default()
intents.message_content = True
intents.members = True


class DisBot(commands.Bot):
    """DisBot Discord 机器人主类"""

    def __init__(self) -> None:
        super().__init__(
            command_prefix=COMMAND_PREFIX,
            intents=intents,
            help_command=None,
            description="DisBot - 基于 Python 3.15 的 Discord 机器人",
        )

    async def setup_hook(self) -> None:
        """启动时加载扩展"""
        logger.info("正在初始化 %s ...", BOT_NAME)

    async def on_ready(self) -> None:
        """机器人就绪事件"""
        logger.info("%s 已上线！", BOT_NAME)
        logger.info("用户名：%s", self.user.name)
        logger.info("用户 ID：%s", self.user.id)
        logger.info("discord.py 版本：%s", discord.__version__)
        logger.info("-" * 30)

    async def on_command_error(self, ctx: commands.Context, error: commands.CommandError) -> None:
        """命令错误处理"""
        if isinstance(error, commands.CommandNotFound):
            return
        if isinstance(error, commands.MissingRequiredArgument):
            await ctx.send("❌ 缺少必要参数，请检查命令用法。")
        elif isinstance(error, commands.CommandOnCooldown):
            await ctx.send(f"⏳ 命令冷却中，请在 {error.retry_after:.1f} 秒后重试。")
        else:
            logger.error("命令错误：%s", error)
            await ctx.send("❌ 执行命令时发生错误。")


# -------------------- 事件 --------------------


@DisBot.event  # type: ignore[attr-defined]
async def on_message(message: discord.Message) -> None:
    """监听所有消息"""
    # 忽略机器人自己的消息
    if message.author == bot.user:
        return

    # 简单的文本响应示例
    if message.content.lower() in ("hi", "hello", "你好"):
        await message.channel.send(f"你好！{message.author.mention}，我是 {BOT_NAME}。")

    # 继续处理命令
    await bot.process_commands(message)


# -------------------- 命令 --------------------


@bot.command(name="ping", help="检查机器人延迟")
async def ping(ctx: commands.Context) -> None:
    """返回机器人与 Discord 的延迟（毫秒）"""
    latency = round(bot.latency * 1000)
    await ctx.send(f"🏓 Pong! 延迟：{latency}ms")


@bot.command(name="hello", help="向机器人打招呼")
async def hello(ctx: commands.Context) -> None:
    """向用户打招呼"""
    await ctx.send(f"你好！{ctx.author.mention}，我是 {BOT_NAME}，很高兴为你服务！")


@bot.command(name="info", help="显示机器人信息")
async def info(ctx: commands.Context) -> None:
    """显示机器人基本信息"""
    embed = discord.Embed(
        title=f"{BOT_NAME} 信息",
        description="基于 Python 3.15 和 discord.py 的 Discord 机器人",
        color=discord.Color.blue(),
    )
    embed.add_field(name="机器人名称", value=BOT_NAME, inline=True)
    embed.add_field(name="命令前缀", value=COMMAND_PREFIX, inline=True)
    embed.add_field(name="Python 版本", value="3.15", inline=True)
    embed.add_field(
        name="服务器数量",
        value=str(len(bot.guilds)),
        inline=True,
    )
    embed.set_footer(text=f"请求者：{ctx.author.display_name}")
    await ctx.send(embed=embed)


@bot.command(name="clear", help="清除消息（需要管理员权限）")
@commands.has_permissions(manage_messages=True)
async def clear(ctx: commands.Context, amount: int = 5) -> None:
    """批量删除消息，默认 5 条"""
    if amount < 1 or amount > 100:
        await ctx.send("❌ 删除数量必须在 1 到 100 之间。")
        return
    deleted = await ctx.channel.purge(limit=amount + 1)  # +1 包含命令消息本身
    await ctx.send(f"🧹 已清除 {len(deleted) - 1} 条消息。", delete_after=5)


@clear.error
async def clear_error(ctx: commands.Context, error: commands.CommandError) -> None:
    if isinstance(error, commands.MissingPermissions):
        await ctx.send("❌ 你没有管理消息的权限。")


# 机器人实例
bot = DisBot()


def main() -> None:
    """程序入口"""
    if not TOKEN:
        logger.error("未设置 DISCORD_TOKEN 环境变量，请参考 .env.example 配置。")
        raise SystemExit(1)
    bot.run(TOKEN)


if __name__ == "__main__":
    main()