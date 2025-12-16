import discord
from discord.ext import commands, tasks
from discord.ui import Button, View
from datetime import datetime, timedelta
from dotenv import load_dotenv
import os 
from keep_alive import keep_alive

# --- Load env ---
load_dotenv()

TOKEN = os.getenv("TOKEN")
if not TOKEN:
    raise SystemExit("❌ TOKEN introuvable dans .env")

CHANNEL_ID = int(os.getenv("CHANNEL_ID"))
if not CHANNEL_ID:
    raise SystemExit("❌ CHANNEL_ID introuvable dans .env")

PING_USER_ID = int(os.getenv("PING_USER_ID"))
if not PING_USER_ID:
    raise SystemExit("❌ PING_USER_ID introuvable dans .env")



intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    bot.add_view(AbsenceView())  # ✅ indispensable
    await bot.tree.sync()
    print(f"Connecté en tant que {bot.user}")



# ---------- MODAL ----------
class AbsenceModal(discord.ui.Modal, title="Déclaration d'absence"):
    nom = discord.ui.TextInput(
        label="Nom",
        placeholder="Ton nom",
        required=True
    )

    duree = discord.ui.TextInput(
        label="Durée de l'absence",
        placeholder="Ex: 3 jours",
        required=True
    )

    raison = discord.ui.TextInput(
        label="Raison",
        style=discord.TextStyle.paragraph,
        required=True
    )

    async def on_submit(self, interaction: discord.Interaction):
        channel = await bot.fetch_channel(CHANNEL_ID)


        await channel.send(
            f"<@{PING_USER_ID}>\n"
            f"**Nouvelle absence déclarée**\n\n"
            f"👤 Nom : {self.nom}\n"
            f"⏱️ Durée : {self.duree}\n"
            f"📄 Raison : {self.raison}"
        )

        await interaction.response.send_message(
            "Ton absence a bien été envoyée ✅",
            ephemeral=True
        )

# ---------- BOUTON ----------
class AbsenceView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)  # ✅ View persistante

    @discord.ui.button(
        label="Absence",
        style=discord.ButtonStyle.danger,
        custom_id="absence_button"  # ✅ OBLIGATOIRE
    )
    async def absence_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(AbsenceModal())


# ---------- COMMANDE ----------
@bot.tree.command(name="absence-panel", description="Afficher le bouton d'absence")
async def absence_panel(interaction: discord.Interaction):
    await interaction.response.send_message(
        "Clique sur le bouton pour déclarer une absence",
        view=AbsenceView()
    )
keep_alive()
bot.run(TOKEN)




