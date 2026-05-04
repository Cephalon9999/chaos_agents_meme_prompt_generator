import streamlit as st

st.title('Chaos Agents Meme Prompt Generator')

trial_name = st.text_input('Trial Name')
st.success("Example: Gold, Silver, Accord Wars")
trial_number = st.text_input('Trial Number')
st.success('Example: 1, 2, 6')
reason1 = st.text_input('1st Question')
st.success("Example: Can't Survive against the Shardstorm?")
reason2 = st.text_input('2nd Question')
st.success("Example: Got your KO stolen?")

trial_name2 = trial_name.upper()

if st.button('Generate Prompt'):
    st.write(trial_name, ' Trial #', trial_number, 'Recap')
    st.write("")
    st.write("Good day, fellow Broker, Couldn't made it in time to participate in the ", trial_name, ' Trial #', trial_number,'? ', reason1, reason2, "It's 2027 and you just started playing Chaos Agents?")
    st.write("")
    st.write("Don't worry, I gotchu!")
    st.write('')
    st.write('I bring you the COMPLETE',trial_name2, 'TRIAL #', trial_number, 'RECAP in one pic...')
    st.write('...No context needed:')