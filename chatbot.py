import streamlit as st

# 1. Inject custom CSS
st.markdown("""
<style>
/* Floating Popover Button Container */
div[data-testid="stPopover"] {
    position: fixed;
    bottom: 30px;
    left: 10px;
    z-index: 9999;
}

/* Make the button perfectly circular */
div[data-testid="stPopover"] button {
    height: 60px !important;
    width: 60px !important;
    border-radius: 50% !important;
    padding: 0 !important;

    display: flex !important;
    align-items: center !important;
    justify-content: center !important;

    background-color: #1E3A8A !important;
    color: white !important;
    font-size: 22px !important;

    border: none !important;
    box-shadow: 0px 4px 12px rgba(0,0,0,0.3) !important;
    transition: transform 0.2s ease-in-out !important;
}

/* Hover animation */
div[data-testid="stPopover"] button:hover {
    transform: scale(1.1);
}
/*Chat Window (Popover Body) made larger */
div[data-testid="stPopoverBody"] {
    width: 500px !important; /* Increased from 350px */
    height: 600px !important; /* Increased from 500px */
    padding: 15px;
    border-radius: 15px;
    box-shadow: 0px 8px 16px rgba(0,0,0,0.2);
    border: 1px solid #ddd;
}

/* Container for user messages */
.chat-row-user {
    display: flex;
    flex-direction: row-reverse; 
    align-items: flex-end; 
    margin-bottom: 15px;
    width: 100%;
}
/* Container for assistant messages */
.chat-row-assistant {
    display: flex;
    flex-direction: row; 
    align-items: flex-end;
    margin-bottom: 15px;
    width: 100%;
}
/* Styling for the icon circle */
.chat-icon {
    width: 30px;
    height: 30px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 18px;
    background-color: darkgrey; 
    margin: 0 8px; 
    flex-shrink: 0; 
}
/* Styling for the bubbles */
.user-bubble {
    background-color: #0b93f6; 
    color: white;
    padding: 10px 12px;
    border-radius: 20px 20px 5px 20px;
    max-width: 75%;
    font-family: sans-serif;
    font-size: 14px;
}
.assistant-bubble {
    background-color: #e5e5ea; 
    color: black;
    padding: 10px 12px;
    border-radius: 20px 20px 20px 5px;
    max-width: 75%;
    font-family: sans-serif;
    font-size: 14px;
}
</style>
""", unsafe_allow_html=True)

# 2. Helper function to render the HTML bubbles with icons
def display_message(role, content):
    if role == "user":
        st.markdown(f'''
            <div class="chat-row-user">
                <div class="chat-icon">👤</div>
                <div class="user-bubble">{content}</div>
            </div>
        ''', unsafe_allow_html=True)
    else:
        st.markdown(f'''
            <div class="chat-row-assistant">
                <div class="chat-icon">🤖</div>
                <div class="assistant-bubble">{content}</div>
            </div>
        ''', unsafe_allow_html=True)

# Initial chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Callback function to handle input submission
def handle_submit():
    prompt = st.session_state.widget_input
    if prompt:
        st.session_state.messages.append({"role": "user", "content": prompt})
        st.session_state.messages.append({"role": "assistant", "content": f"{prompt}"})
        st.session_state.widget_input = "" 

# 3. Create the floating button and window
with st.popover("💬"):
    
    # Custom Header inside the popover
    st.markdown("""
    <div style="background-color: #1E3A8A; padding: 10px; border-radius: 10px; text-align: center; margin-bottom: 15px;">
        <h3 style="color: white; margin: 0; font-size: 18px;">Navetra Chatbot</h3>
    </div>
    """, unsafe_allow_html=True)

    #Increased the container height to fit the taller popover window
    chat_container = st.container(height=400) 
    
    with chat_container:
        for message in st.session_state.messages:
            display_message(message["role"], message["content"])

    # Text input for chat
    st.text_input("Type your message...", key="widget_input", on_change=handle_submit)