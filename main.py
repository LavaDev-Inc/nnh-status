import discord
from discord.ext import commands, tasks
import datetime
import psutil

TOKEN = 'YOUR_BOT_TOKEN'
STATUS_CHANNEL_ID = YOUR_CHANNEL_ID
UPDATE_INTERVAL_SECONDS = 120

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

status_message = None

def get_uptime():
    boot_timestamp = psutil.boot_time()
    boot_time = datetime.datetime.fromtimestamp(boot_timestamp)
    now = datetime.datetime.now()
    uptime_delta = now - boot_time

    days = uptime_delta.days
    hours, remainder = divmod(uptime_delta.seconds, 3600)
    minutes, seconds = divmod(remainder, 60)

    uptime_str_parts = []
    if days > 0:
        uptime_str_parts.append(f"{days}d")
    if hours > 0:
        uptime_str_parts.append(f"{hours}h")
    if minutes > 0:
        uptime_str_parts.append(f"{minutes}m")
    if not uptime_str_parts:
        uptime_str_parts.append(f"{seconds}s")

    return " ".join(uptime_str_parts)

def create_progress_bar(percentage, length=15):
    filled_length = int(length * percentage / 100)
    bar = '█' * filled_length + '░' * (length - filled_length)
    return f"[{bar}] {percentage:.1f}%"

def get_status_embed():
    cpu_usage = psutil.cpu_percent(interval=None)
    ram_info = psutil.virtual_memory()
    ram_usage = ram_info.percent
    disk_info = psutil.disk_usage('/')
    disk_usage = disk_info.percent

    uptime_str = get_uptime()

    color = discord.Color.green()
    if cpu_usage > 70 or ram_usage > 70 or disk_usage > 85:
        color = discord.Color.orange()
    if cpu_usage > 90 or ram_usage > 90 or disk_usage > 95:
        color = discord.Color.red()

    embed = discord.Embed(
        title="🖥️ VPS Node Status",
        description="Real-time performance metrics for our server.",
        color=color,
        timestamp=datetime.datetime.now(datetime.timezone.utc)
    )

    embed.add_field(name="⬆️ Uptime", value=f"`{uptime_str}`", inline=False)
    embed.add_field(name="🧠 CPU Usage", value=f"`{create_progress_bar(cpu_usage)}`", inline=False)
    embed.add_field(name="💾 RAM Usage", value=f"`{create_progress_bar(ram_usage)}`", inline=False)
    embed.add_field(name="💽 Disk Usage", value=f"`{create_progress_bar(disk_usage)}`", inline=False)

    embed.set_footer(text=f"NNH Status APP | Updates every {UPDATE_INTERVAL_SECONDS // 60} minutes",
                     icon_url=bot.user.avatar.url if bot.user and bot.user.avatar else discord.Embed.Empty)

    return embed

@tasks.loop(seconds=UPDATE_INTERVAL_SECONDS)
async def update_status_message_loop():
    global status_message
    channel = bot.get_channel(STATUS_CHANNEL_ID)

    if not channel:
        print(f"Error: Status channel with ID {STATUS_CHANNEL_ID} not found. Please check configuration.")
        return

    embed = get_status_embed()

    if status_message:
        try:
            await status_message.edit(embed=embed)
            print(f"Status message updated successfully in #{channel.name}.")
        except discord.NotFound:
            print("Original status message not found (perhaps deleted?), sending a new one.")
            status_message = await channel.send(embed=embed)
        except discord.Forbidden:
            print(f"Error: Bot lacks permissions to edit messages in #{channel.name}.")
        except Exception as e:
            print(f"An unexpected error occurred while editing status message: {e}")
    else:
        try:
            status_message = await channel.send(embed=embed)
            print(f"Status message sent successfully to #{channel.name}.")
        except discord.Forbidden:
            print(f"Error: Bot lacks permissions to send messages in #{channel.name}.")
        except Exception as e:
            print(f"An unexpected error occurred while sending status message: {e}")

@bot.event
async def on_ready():
    print(f'Logged in as {bot.user.name} ({bot.user.id})')
    print('------')
    if not update_status_message_loop.is_running():
        update_status_message_loop.start()
        print("Status update loop started.")

@bot.command(name='status')
@commands.has_permissions(manage_channels=True)
async def send_initial_status(ctx):
    global status_message
    
    try:
        await ctx.message.delete()
    except discord.Forbidden:
        print("Bot does not have permissions to delete command messages.")
    except Exception as e:
        print(f"Error deleting command message: {e}")

    channel = bot.get_channel(STATUS_CHANNEL_ID)
    if not channel:
        await ctx.send(f"Error: Status channel with ID `{STATUS_CHANNEL_ID}` not found. Please configure `STATUS_CHANNEL_ID`.", delete_after=10)
        return

    if status_message:
        try:
            await status_message.delete()
            status_message = None
        except discord.NotFound:
            print("Previous status message not found, proceeding to send a new one.")
            status_message = None
        except discord.Forbidden:
            await ctx.send(f"Error: Bot lacks permissions to delete the previous status message in {channel.mention}.", delete_after=10)
            return
        except Exception as e:
            print(f"An unexpected error occurred while deleting previous status message: {e}")

    embed = get_status_embed()
    try:
        status_message = await channel.send(embed=embed)
        await ctx.send(f"VPS Status message initiated/refreshed in {channel.mention}.", delete_after=5)
    except discord.Forbidden:
        await ctx.send(f"Error: Bot lacks permissions to send messages in {channel.mention}.", delete_after=10)
    except Exception as e:
        await ctx.send(f"An unexpected error occurred while sending the status message: {e}", delete_after=10)

@bot.command(name='stopstatus')
@commands.has_permissions(manage_channels=True)
async def stop_status_updates(ctx):
    global status_message
    if update_status_message_loop.is_running():
        update_status_message_loop.stop()
        if status_message:
            try:
                await status_message.delete()
            except discord.NotFound:
                pass
            except discord.Forbidden:
                await ctx.send("Could not delete the status message due to permissions.", delete_after=5)
            status_message = None
        await ctx.send("VPS Status updates stopped and message removed.", delete_after=5)
        print("Status update loop stopped.")
    else:
        await ctx.send("VPS Status updates are not currently running.", delete_after=5)

@bot.command(name='startstatus')
@commands.has_permissions(manage_channels=True)
async def start_status_updates(ctx):
    if not update_status_message_loop.is_running():
        update_status_message_loop.start()
        await ctx.send("VPS Status updates started.", delete_after=5)
        print("Status update loop started.")
    else:
        await ctx.send("VPS Status updates are already running.", delete_after=5)

@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.MissingPermissions):
        await ctx.send("You don't have the necessary permissions to use this command.", delete_after=5)
    elif isinstance(error, commands.CommandNotFound):
        pass
    else:
        print(f"An unhandled error occurred in command '{ctx.command}': {error}")
        await ctx.send(f"An unexpected error occurred: `{error}`", delete_after=10)

if __name__ == '__main__':
    try:
        bot.run(TOKEN)
    except discord.LoginFailure:
        print("ERROR: Invalid Bot Token. Please check your 'TOKEN' variable in the configuration.")
    except Exception as e:
        print(f"An unexpected error occurred during bot startup: {e}")
