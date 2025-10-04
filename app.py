import streamlit as st
import google.generativeai as genai

# ============================================
# 🔑 PUT YOUR API KEY HERE
# ============================================
GEMINI_API_KEY = "YOUR_API_KEY"  # Replace with your actual API key
# ============================================

# Set page configuration
st.set_page_config(page_title="Gemini Chatbot", page_icon="🤖")

# Display title
st.title("🤖 Gemini Chatbot")
st.caption("Powered by Google Gemini AI")

# Initialize chat history in session state
if "messages" not in st.session_state:
    st.session_state.messages = []

if "chat" not in st.session_state:
    st.session_state.chat = None

# Configure Gemini
try:
    genai.configure(api_key=GEMINI_API_KEY)
    
    # Initialize the chat model
    if st.session_state.chat is None:
        model = genai.GenerativeModel('gemini-2.5-flash')
        st.session_state.chat = model.start_chat(history=[])
    
    # Display chat messages from history
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
    
    # Accept user input
    if prompt := st.chat_input("What would you like to talk about?"):
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        # Display user message
        with st.chat_message("user"):
            st.markdown(prompt)
        
        # Generate bot response
        with st.chat_message("assistant"):
            message_placeholder = st.empty()
            
            try:
                # Send message to Gemini
                response = st.session_state.chat.send_message(prompt)
                full_response = response.text
                
                message_placeholder.markdown(full_response)
                
                # Add assistant response to chat history
                st.session_state.messages.append({"role": "assistant", "content": full_response})
                
            except Exception as e:
                error_message = f"Error: {str(e)}"
                message_placeholder.markdown(error_message)
                st.session_state.messages.append({"role": "assistant", "content": error_message})

except Exception as e:
    st.error(f"Failed to configure Gemini: {str(e)}")
    st.info("Please make sure you've added your API key at the top of the code.")

# Sidebar
with st.sidebar:
    st.header("💬 Chat Options")
    
    if st.button("Clear Chat History"):
        st.session_state.messages = []
        st.session_state.chat = None
        st.rerun()
    
    st.markdown("---")
    st.markdown("### About")
    st.markdown("This chatbot uses Google Gemini AI for intelligent responses.")
    
    st.markdown("---")
    st.markdown("### Setup")
    st.markdown("""
    To get your API key:
    1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
    2. Sign in and create a free API key
    3. Replace `your-api-key-here` in the code
    """)