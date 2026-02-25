import discord
from discord.ext import commands
from discord import app_commands
import os

TOKEN = os.getenv("TOKEN")

intents = discord.Intents.default()
intents.guilds = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

class TicketSelect(discord.ui.Select):
    def __init__(self):
        options = [
            discord.SelectOption(label="Zakup", description="Kliknij aby dokonać zakupu!", emoji="🛒"),
            discord.SelectOption(label="Sprzedaż", description="Kliknij aby dokonać sprzedaży", emoji="💰"),
            discord.SelectOption(label="Auto Rynek", description="Kliknij aby dokonać zakupu", emoji="🏪"),
            discord.SelectOption(label="Pomoc", description="Kliknij aby otrzymać pomoc", emoji="🛠️"),
            discord.SelectOption(label="Do właściciela", description="Kliknij aby stworzyć ticket do właściciela", emoji="📩"),
        ]
        super().__init__(placeholder="❌ Kliknij aby wybrać kategorię!", options=options)

    async def callback(self, interaction: discord.Interaction):
        guild = interaction.guild
        user = interaction.user
        category_name = self.values[0]

        overwrites = {
            guild.default_role: discord.PermissionOverwrite(read_messages=False),
            user: discord.PermissionOverwrite(read_messages=True, send_messages=True),
        }

        channel = await guild.create_text_channel(
            name=f"ticket-{user.name}",
            overwrites=overwrites
        )

        await channel.send(f"{user.mention} 🎫 Ticket utworzony!\nKategoria: **{category_name}**")
        await interaction.response.send_message(
            f"✅ Utworzyłem ticket: {channel.mention}",
            ephemeral=True
        )

class TicketView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
        self.add_item(TicketSelect())

@bot.event
async def on_ready():
    print(f"Zalogowano jako {bot.user}")
    bot.add_view(TicketView())

@bot.tree.command(name="ticketpanel", description="Tworzy panel ticketów")
async def ticketpanel(interaction: discord.Interaction):

    embed = discord.Embed(
        title="🎫 ANARCHIA EXCHANGE × TICKET",
        description="Jeśli chcesz stworzyć ticket, wybierz opcję z menu poniżej!\n\nNie pinguj nadmiernie administracji.",
        color=0x2f3136
    )

    embed.set_image(url="TUTAJ_WKLEJ_LINK_DO_BANERU")

    await interaction.response.send_message(embed=embed, view=TicketView())

bot.run(TOKEN)
