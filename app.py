import streamlit as st

st.title("Attendance Calculator")

total = st.number_input("Total classes", min_value=1, value=40)
attended = st.number_input("Attended classes", min_value=0, max_value=total)

percent = attended / total * 100
st.write("Attendance:", round(percent, 1), "%")

if percent >= 75:
    skip = attended * 4 // 3 - total
    st.success(f"You can skip {skip} class(es)")
else:
    need = 3 * total - 4 * attended
    st.error(f"You need to attend the next {need} class(es) without a break")