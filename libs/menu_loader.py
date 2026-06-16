import json

def load_menu():

    with open("menu.json", "r") as f:
        json_data = json.load(f)

        menu_text = ""

        for product, price in json_data.items():
            menu_text += f"🍰 {product} - ₹{price}\n"

        return menu_text



# import json

# menu_text = ""

# # for product, price in menu.items():
# #     menu_text += f"🍰 {product} - ₹{price}\n"
# def load_menu():
#     with open("menu.json", "r") as f:
#        json_data = json.load(f)
#        for product, price in json_data.items():
#            menu_text += f"🍰 {product} - ₹{price}\n"
#     return menu_text