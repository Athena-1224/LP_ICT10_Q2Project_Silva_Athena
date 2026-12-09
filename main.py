from pyscript import document

club_members = [
    "yna sabulao",
    "athena silva",
    "divine lipura",
    "gabby chua",
    "micaiah robles",
    "johann magno",
    "sophie gamban",
    "jacob opilla",
    "kate velo",
    "luis solis",
    "rebecca vinco",
    "manila martinez",
    "youngeun song",
    "keiko santos",
    "pio serdena",
    "nathan bernaldez",
]


def candidate_checker(event):
    first_name = document.getElementById("first_name").value.strip()
    last_name = document.getElementById("last_name").value.strip()
    candidate = f"{first_name} {last_name}".strip()
    is_member = candidate.lower() in club_members

    message = (
        f"Congratulations, {candidate}! You are now part of the Glee Club."
        if is_member
        else f"Sorry, {candidate}, your name is not on the list. See you next year?"
    )
    document.getElementById("result").innerHTML = message
