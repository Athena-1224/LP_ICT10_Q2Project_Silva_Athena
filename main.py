from pyscript import document


def candidate_checker(e):
    club_members = {
        "trent deinla",
        "gerard rubillos",
        "thea chua",
        "hanz las pinas",
        "angelik milo",
        "ava ocampo",
        "adrianna rufo",
        "katie jayme",
        "zara laca",
        "athena silva",
        "manila martinez",
        "yna sabulao",
        "rebecca vinco",
        "gabby chua",
        "luis solis",
    }
    f_name = document.getElementById("first_name").value.strip()
    l_name = document.getElementById("last_name").value.strip()
    candidate = f"{f_name} {l_name}".strip()
    member_checker = candidate.lower() in club_members
    messages = (
        f"Sorry {candidate}, your name is not on the list.",
        f"Congratulations {candidate}! You are now part of the Glee club.",
    )
    document.getElementById("result").innerHTML = messages[member_checker]


def result_checker(e):
    grade7 = {"Trent Deinla", "Gerard Rubillos", "Thea Chua"}
    grade8 = {"Hanz Las Pinas", "Angelik Milo", "Ava Ocampo"}
    grade9 = {"Adrianna Rufo", "Katie Jayme", "Zara Laca"}
    grade10 = {"Athena Silva", "Manila Martinez", "Yna Sabulao", "Rebecca Vinco", "Gabby Chua", "Luis Solis"}
    first_name = document.getElementById("first_name").value.strip()
    last_name = document.getElementById("last_name").value.strip()
    new_member = f"{first_name} {last_name}".strip()

    all_members = grade7 | grade8 | grade9 | grade10
    if new_member:
        all_members.add(new_member) #to add the new member

    total_members = len(all_members)
    members_list = "<br>".join(sorted(all_members))
    document.getElementById("output").innerHTML = (
        f"All members:<br>{members_list}<br><br>Total members: {total_members}"
    )


# Skills test - 2nd Quarter
non_metals = {
    "H": ("Hydrogen", "1", "1.008"),
    "C": ("Carbon", "6", "12.011"),
    "N": ("Nitrogen", "7", "14.007"),
    "O": ("Oxygen", "8", "15.999"),
    "P": ("Phosphorus", "15", "30.974"),
    "S": ("Sulfur", "16", "32.065"),
    "Se": ("Selenium", "34", "78.96"),
    "Cl": ("Chlorine", "17", "35.45"),
    "Ne": ("Neon", "10", "20.180"),
    "Xe": ("Xenon", "54", "131.293"),
}


def element_checker(e):
    document.getElementById("result").innerHTML = " "
    symbol = document.getElementById("element_name").value.strip()
    symbol = symbol[:1].upper() + symbol[1:].lower()
    result = non_metals.get(symbol, ("Element not found", "-", "-"))
    document.getElementById("result").innerHTML = f"""
    <b>Symbol:</b> {symbol}<br>
    <b>Element:</b> {result[0]}<br>
    <b>Atomic Number:</b> {result[1]}<br>
    <b>Atomic Mass:</b> {result[2]}
    """
