import streamlit as st
from agent.fetch_trends import fetch_all_trends
from agent.generate_script import generate_script
from agent.storage import init_db, get_scripts
from agent.media_fetcher import get_image, get_video

# Initialize database
init_db()

st.set_page_config(page_title="YouTube Tech Agent", page_icon="logo.png", layout="wide")

st.title("🤖 YouTube Tech Agent")

option = st.radio("Choose an option", ["Fetch Trending Topics", "Custom Topic"])

if option == "Fetch Trending Topics":
    if st.button("Get Trends"):
        topics = fetch_all_trends()
        if topics:
            for t in topics:
                st.write(f"🔹 {t}")

elif option == "Custom Topic":
    topic = st.text_input("Enter your own topic:")
    if st.button("Generate Script") and topic:
        script = generate_script(topic)
        st.subheader("📜 Generated Script")
        st.text_area("Script", script, height=300)

        img = get_image(topic)
        vid = get_video(topic)

        if img:
            st.image(img, caption="Suggested Image")
        if vid:
            st.video(vid)

# Show previous scripts
st.sidebar.header("🗂 Saved Scripts")
for t, s in get_scripts():
    st.sidebar.write(f"**{t}**")
