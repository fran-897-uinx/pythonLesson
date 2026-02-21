

def userDetails(firstname, lastname, tribe , *languages):
    username = f"{firstname} {lastname}"
    return (
        "username: ", username,
        "tribe: ", tribe,
        "languages: ", languages
    )
language = ["igbo","yoruba"]
mark = userDetails("john","mark", "Imo", "igbo", "yoruba","ebony")

# print(mark)


