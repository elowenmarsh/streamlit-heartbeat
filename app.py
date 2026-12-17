import streamlit as st
from datetime import datetime, timezone

st.write("ok")
st.write(datetime.now(timezone.utc).isoformat())



