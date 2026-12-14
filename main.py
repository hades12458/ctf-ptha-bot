import os
import discord

TOKEN = os.environ["DISCORD_TOKEN"]
GUILD_ID = 1582013668361642079
CHANNEL_ID = 1582014104342765681
MESSAGE_ID = 1582028165226700892

SIO1 = 1582031517314457633
SIO2 = 1582031539473223831

ROLES = {
    "1️⃣": [SIO1, 1582026703088259192],
    "2️⃣": [SIO1, 1582026725209014563],
    "3️⃣": [SIO2, 1582026747447218278],
    "4️⃣": [SIO2, 1582026770046124032],
}

intents = discord.Intents.default()
intents.guilds = True
intents.reactions = True

client = discord.Client(intents=intents)


@client.event
async def on_ready():
    print(f"Connecté en tant que {client.user} — reaction-role actif")


async def get_member(guild, user_id):
    member = guild.get_member(user_id)
    if member:
        return member
    try:
        return await guild.fetch_member(user_id)
    except (discord.NotFound, discord.HTTPException):
        return None


@client.event
async def on_raw_reaction_add(payload):
    if payload.message_id != MESSAGE_ID or payload.user_id == client.user.id:
        return
    role_ids = ROLES.get(str(payload.emoji))
    if not role_ids:
        return
    guild = client.get_guild(GUILD_ID)
    if not guild:
        return
    member = await get_member(guild, payload.user_id)
    roles = [guild.get_role(rid) for rid in role_ids]
    if member and all(roles):
        try:
            await member.add_roles(*roles, reason="Reaction role")
        except discord.Forbidden:
            pass


@client.event
async def on_raw_reaction_remove(payload):
    if payload.message_id != MESSAGE_ID:
        return
    role_ids = ROLES.get(str(payload.emoji))
    if not role_ids:
        return
    guild = client.get_guild(GUILD_ID)
    if not guild:
        return
    member = await get_member(guild, payload.user_id)
    roles = [guild.get_role(rid) for rid in role_ids]
    if member and all(roles):
        try:
            await member.remove_roles(*roles, reason="Reaction role")
        except discord.Forbidden:
            pass


client.run(TOKEN)
