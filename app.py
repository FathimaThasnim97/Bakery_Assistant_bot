import streamlit as st
import libs.menu_loader as menu_loader
from libs.send_message_to_llm import send_message_to_llm,start_session

#cake menu
menu = menu_loader.load_menu()


# menu_text = ""

# for product, price in menu.items():
#     menu_text += f"🍰 {product} - ₹{price}\n"

st.title("Home Bakery products")
st.write("Welcome to the Bakery Chatbot!")
st.markdown("This chatbot can help you with your home bakery-related queries. we are serving frshly baked products at your doorstep.|COD available|")

if "messages" not in st.session_state:
    start_session()
    welcome_message = (
    f"Hello! Welcome to our home bakery 😊\n\n"
    f"Here are the products available in our bakery along with their prices:\n\n"
    f"{menu}\n\n"
    f"Would you like to order today?"
)
    st.session_state["messages"] = [{
        "role" : "assistant",
        "content":welcome_message
    }]

# for product, price in menu.items():
#     st.write(f"{product}: INR - {price}")



user_input = st.chat_input("Ask me anything about our bakery products:")
if user_input:
    st.session_state["messages"].append({"role": "user", "content": user_input})
    llm_response = send_message_to_llm(user_input)
    st.session_state["messages"].append({"role": "assistant", "content": llm_response}) #to store the response from llm in session state

    # [
    #     {
    #         "role": "assistant",
    #         "content": "Sure! I can help you with that. What would you like to know about our bakery products?"
    #     },
    #     {
    #         "role": "user",
    #         "content": "What are the prices of your cakes?"
    #     }
    # ]

for msg in st.session_state.get("messages", []):
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])