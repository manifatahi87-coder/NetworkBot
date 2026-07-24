import discord
from discord.ui import Button, View
from discord.ext import commands
from discord.ui import Button, View

bot = commands.Bot(
    command_prefix="!",
    intents=discord.Intents.all(),
    help_command=None
)


my_list1 = {
    "/30": "255.255.255.252",
    "/29": "255.255.255.248",
    "/28": "255.255.255.240",
    "/27": "255.255.255.224",
    "/26": "255.255.255.192",
    "/25": "255.255.255.128",
    "/24": "255.255.255.0",
    "/23": "255.255.254.0",
    "/22": "255.255.252.0",
    "/21": "255.255.248.0",
    "/20": "255.255.240.0",
    "/19": "255.255.224.0",
    "/18": "255.255.192.0",
    "/17": "255.255.128.0",
    "/16": "255.255.0.0",
}


@bot.event
async def on_ready():
    print(f"{bot.user} Online")


@bot.command()
async def prefix(ctx, value):

    if value in my_list1:

        msg = f"""
The Subnet Is:

{my_list1[value]}
"""

        await ctx.send(f"```{msg}```")

    else:
        await ctx.send("Prefix اشتباه است")

my_list12 = {
    "255.255.255.252": {
        "prefix": "/30",
        "address": 4,
        "host": 2,
        "class_c": "1/64",
    },

    "255.255.255.248": {
        "prefix": "/29",
        "address": 8,
        "host": 6,
        "class_c": "1/32",
    },

    "255.255.255.240": {
        "prefix": "/28",
        "address": 16,
        "host": 14,
        "class_c": "1/16",
    },

    "255.255.255.224": {
        "prefix": "/27",
        "address": 32,
        "host": 30,
        "class_c": "1/8",
    },

    "255.255.255.192": {
        "prefix": "/26",
        "address": 64,
        "host": 62,
        "class_c": "1/4",
    },

    "255.255.255.128": {
        "prefix": "/25",
        "address": 128,
        "host": 126,
        "class_c": "1/2",
    },

    "255.255.255.0": {
        "prefix": "/24",
        "address": 256,
        "host": 254,
        "class_c": "1",
    },

    "255.255.254.0": {
        "prefix": "/23",
        "address": 512,
        "host": 510,
        "class_c": "2",
    },

    "255.255.252.0": {
        "prefix": "/22",
        "address": 1024,
        "host": 1022,
        "class_c": "4",
    },

    "255.255.248.0": {
        "prefix": "/21",
        "address": 2048,
        "host": 2046,
        "class_c": "8",
    },

    "255.255.240.0": {
        "prefix": "/20",
        "address": 4096,
        "host": 4094,
        "class_c": "16",
    },

    "255.255.224.0": {
        "prefix": "/19",
        "address": 8192,
        "host": 8190,
        "class_c": "32",
    },

    "255.255.192.0": {
        "prefix": "/18",
        "address": 16384,
        "host": 16382,
        "class_c": "64",
    },

    "255.255.128.0": {
        "prefix": "/17",
        "address": 32768,
        "host": 32766,
        "class_c": "128",
    },

    "255.255.0.0": {
        "prefix": "/16",
        "address": 65536,
        "host": 65534,
        "class_c": "256",
    }
}


@bot.command()
async def subnet(ctx, mask):

    if mask in my_list12:

        info = my_list12[mask]

        msg = f"""
Prefix = {info['prefix']}
Address = {info['address']}
Host = {info['host']}
Amount of Class C = {info['class_c']}
"""

        await ctx.send(f"```{msg}```")

    else:
        await ctx.send("Subnet اشتباه است")


import ipaddress


@bot.command()
async def ip(ctx, address):

    try:

        ip1 = ipaddress.ip_network(address, strict=False)

        msg = f"""
Network Address:
{ip1.network_address}

Broadcast:
{ip1.broadcast_address}

Number Address:
{ip1.num_addresses}

Prefix:
{ip1.prefixlen}
"""

        await ctx.send(f"```{msg}```")


    except:

        await ctx.send("IP کامل نیست یا اشتباه است")



@bot.command()
async def vlsm(ctx, network, *hosts):

    try:

        net = ipaddress.ip_network(network)

        hosts = [int(x) for x in hosts]

        hosts.sort(reverse=True)

        current = net.network_address

        result = ""

        for h in hosts:

            for prefix in range(32, 0, -1):

                subnet = ipaddress.ip_network(
                    f"{current}/{prefix}",
                    strict=False
                )

                if subnet.num_addresses - 2 >= h:

                    result += f"""
Subnet:

Network:
{subnet.network_address}

Prefix:
/{subnet.prefixlen}

Host:
{subnet.num_addresses - 2}

Broadcast:
{subnet.broadcast_address}

------------------
"""

                    current = subnet.broadcast_address + 1
                    break


        await ctx.send(f"```{result}```")


    except:

        await ctx.send("اطلاعات VLSM اشتباه است")

class Menu(View):

    def __init__(self):
        super().__init__(timeout=None)


    @discord.ui.button(
        label="Prefix",
        style=discord.ButtonStyle.primary
    )
    async def prefix_button(self, interaction, button):

        await interaction.response.send_message(
            "Example:\n!prefix /24"
        )


    @discord.ui.button(
        label="Subnet",
        style=discord.ButtonStyle.success
    )
    async def subnet_button(self, interaction, button):

        await interaction.response.send_message(
            "Example:\n!subnet 255.255.255.0"
        )


    @discord.ui.button(
        label="IP Address",
        style=discord.ButtonStyle.secondary
    )
    async def ip_button(self, interaction, button):

        await interaction.response.send_message(
            "Example:\n!ip 192.168.1.0/24"
        )


    @discord.ui.button(
        label="VLSM",
        style=discord.ButtonStyle.danger
    )
    async def vlsm_button(self, interaction, button):

        await interaction.response.send_message(
            "Example:\n!vlsm 192.168.1.0/24 50 20 10"
        )



@bot.command()
async def menu(ctx):

    await ctx.send(
        "Network Calculator",
        view=Menu()
    )


class NetworkMenu(View):

    def __init__(self):
        super().__init__(timeout=None)


    @discord.ui.button(
        label="Prefix",
        emoji="📌",
        style=discord.ButtonStyle.primary,
        row=0
    )
    async def prefix_button(self, interaction, button):

        embed = discord.Embed(
            title="📌 Prefix Calculator",
            description="""
برای تبدیل Prefix به Subnet Mask:

Example:

`!prefix /24`

یا:

`!prefix /27`
""",
            color=0x3498db
        )

        await interaction.response.send_message(
            embed=embed,
            ephemeral=True
        )


    @discord.ui.button(
        label="Subnet",
        emoji="🌐",
        style=discord.ButtonStyle.success,
        row=0
    )
    async def subnet_button(self, interaction, button):

        embed = discord.Embed(
            title="🌐 Subnet Information",
            description="""
برای گرفتن اطلاعات Subnet:

Example:

`!subnet 255.255.255.0`
""",
            color=0x2ecc71
        )

        await interaction.response.send_message(
            embed=embed,
            ephemeral=True
        )


    @discord.ui.button(
        label="IP Address",
        emoji="📡",
        style=discord.ButtonStyle.secondary,
        row=1
    )
    async def ip_button(self, interaction, button):

        embed = discord.Embed(
            title="📡 IP Analyzer",
            description="""
Network و Broadcast را محاسبه می‌کند.

Example:

`!ip 192.168.1.0/24`
""",
            color=0x95a5a6
        )

        await interaction.response.send_message(
            embed=embed,
            ephemeral=True
        )


    @discord.ui.button(
        label="VLSM",
        emoji="🧮",
        style=discord.ButtonStyle.danger,
        row=1
    )
    async def vlsm_button(self, interaction, button):

        embed = discord.Embed(
            title="🧮 VLSM Calculator",
            description="""
ساخت Subnet با تعداد Host مختلف.

Example:

`!vlsm 192.168.1.0/24 50 20 10`
""",
            color=0xe74c3c
        )

        await interaction.response.send_message(
            embed=embed,
            ephemeral=True
        )



@bot.command()
async def panel(ctx):

    embed = discord.Embed(
        title="📡 Network Assistant",
        description="Choose an option",
        color=0x5865F2
    )

    await ctx.send(
        embed=embed,
        view=NetworkMenu()
    )



@bot.event
async def on_ready():

    await bot.change_presence(
        activity=discord.Game(
            name="Network Commands"
        )
    )

    print(f"{bot.user} Online")


@bot.command()
async def help(ctx):

    embed = discord.Embed(
        title="📡 Network Assistant",
        description="Choose one of the buttons below.",
        color=0x5865F2
    )

    await ctx.send(
        embed=embed,
        view=NetworkMenu()
    )

import os

bot.run(os.getenv("TOKEN"))