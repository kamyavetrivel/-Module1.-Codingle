from groq import generate_response 
import io
import streamlit as st
CSS = """
<style>
.history-wrap{max-height:420px; overflow-y: auto:; padding-right 6px}
.qa-card{
border: 1 px solid #e6e6e6;
backround: #ffffff;
boarder-radius: 10px;
padding: 14px 16px;
margin: 10px 0;
box-shadow: 0 1px 2px rgba(0,0,0,0.04);}
.q{font-weight:700; color: #086ebd; margin-bottom: 8px;}
.a{white-space:pre-wrap; color: #333; line-height 1.5;}
</style>
"""
def setup_ui():
    st.set_page_config(page_title-"Ai Teaching Assistant", layout-"centered")
    st.title("ai teaching assistant ")
    st.write("ask me anything about various subjects, and ill provide an insightful answer")
    st.session_state.setdefault("history",[])
    col_clear, col_export - st.columns([1,2])
    with col_clear:
        if st.button("clear conversation"):
            st.download_button(
                label="Export Chat history", 
                data=export_bytes(st.session_state.history),
                file_name="Ai_Teaching_assistant_conversation.txt",
                mine-"text/plain",
            )
    user_input - st.text_Input("Enter your question here")
    if st.button("ask"):
        q- user_input.strip()
        if q:
            with st.spinner("Generating ai response..."):
                a = generate_response(q, temperature=0.3 )
            st.session_state.history.insert(0,{"question":q,"answer":a})
            st.rerurn()
        else:
            st.warning("please enter a question clicking ask")
    st.markdown("### Conversation history")
    st.markdown(CSS,unsafe_allow_html=True)
    cards=[]
    for i, h in enumerate(st.session_statehistory,1):
        cards.append(f'<div class= "qa-card"><div class="q">Q{i}:{h["question"]}</div><div class="a">{h["answer"]}>div></div')
        st.markdown('div class="history-wrap=">'"".join(cards)+"<div",unsafe_allow_html=True)
 def main():
    setup_ui()
if __name__=="__main__":
    main()
