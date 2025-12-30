import streamlit as st
import numpy as np
import plotly.graph_objects as go

# පිටුවේ සැකසුම් (Page Config)
st.set_page_config(page_title="වර්ගජ ප්‍රස්ථාර ගවේෂකය", page_icon="📈", layout="wide")

# ලස්සන CSS මගින් පෙනුම වෙනස් කිරීම (නිවැරදි කරන ලද කොටස)
st.markdown("""
    <style>
    .main {
        background-color: #f0f2f6;
    }
    .stButton>button {
        width: 100%;
        border-radius: 20px;
        background-color: #6c5ce7;
        color: white;
    }
    .main-title {
        color: #2d3436;
        text-align: center;
        font-size: 40px;
        font-weight: bold;
        padding: 20px;
        border-bottom: 2px solid #6c5ce7;
    }
    </style>
    """, unsafe_allow_html=True)

st.markdown('<p class="main-title">📈 වර්ගජ ප්‍රස්ථාර ගවේෂකය (Quadratic Explorer)</p>', unsafe_allow_html=True)

# Sidebar සැකසුම්
st.sidebar.markdown("### ⚙️ පරාමිතීන් වෙනස් කරන්න")
st.sidebar.write("සමීකරණය: y = ax² + bx + c")

a = st.sidebar.slider("a හි අගය", -10.0, 10.0, 1.0, help="x² හි සංගුණකය. මෙය ප්‍රස්ථාරයේ හැඩය තීරණය කරයි.")
b = st.sidebar.slider("b හි අගය", -10.0, 10.0, 0.0)
c = st.sidebar.slider("c හි අගය", -10.0, 10.0, 0.0, help="නියතය. මෙය ප්‍රස්ථාරය y අක්ෂය ඡේදනය කරන තැන පෙන්වයි.")

# ගණනය කිරීම්
x = np.linspace(-10, 10, 400)
y = a * x**2 + b * x + c

# Plotly භාවිතයෙන් ප්‍රස්ථාරය නිර්මාණය කිරීම
fig = go.Figure()

# ප්‍රස්ථාර රේඛාව
fig.add_trace(go.Scatter(x=x, y=y, mode='lines', 
                         line=dict(color='#6c5ce7', width=4),
                         name=f'y = {a}x² + {b}x + {c}',
                         fill='tozeroy', fillcolor='rgba(108, 92, 231, 0.1)'))

# අක්ෂ සහ Grid සැකසුම්
fig.update_layout(
    title=f"සජීවී ප්‍රස්ථාරය: y = {a}x² + {b}x + {c}",
    xaxis_title="x අක්ෂය",
    yaxis_title="y අක්ෂය",
    template="plotly_white",
    hovermode="x unified",
    xaxis=dict(zeroline=True, zerolinewidth=2, zerolinecolor='Black', gridcolor='LightGray'),
    yaxis=dict(zeroline=True, zerolinewidth=2, zerolinecolor='Black', gridcolor='LightGray', range=[-20, 20]),
    height=600
)

# තීරු 2කට බෙදා තොරතුරු පෙන්වීම
col1, col2 = st.columns([2, 1])

with col1:
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("🔍 ප්‍රස්ථාර විශ්ලේෂණය")
    
    # හැඩය පිළිබඳ පණිවිඩ
    if a > 0:
        st.success("✅ මෙය **අවම අගයක්** සහිත උඩුකුරු (Upward) ප්‍රස්ථාරයකි.")
    elif a < 0:
        st.error("✅ මෙය **උපරිම අගයක්** සහිත යටිකුරු (Downward) ප්‍රස්ථාරයකි.")
    else:
        st.warning("⚠️ a = 0 නිසා මෙය සරල රේඛාවකි.")

    # ශීර්ෂය (Vertex) ගණනය කිරීම
    if a != 0:
        vx = -b / (2 * a)
        vy = a * vx**2 + b * vx + c
        st.info(f"📍 **ශීර්ෂය (Vertex):**\n\n x = {vx:.2f} , y = {vy:.2f}")
    
    st.write("---")
    st.write("**සිසුවාට උපදෙස්:**")
    st.write("වම පස ඇති Sliders වෙනස් කර බලන්න. 'a' අගය සෘණ (-) කළ විට ප්‍රස්ථාරය කණපිට හැරෙනවා නේද?")

# පතුලේ සටහන
st.markdown("<br><hr><center><small>නිර්මාණය: ඔබේ අධ්‍යාපන පියස | QR Code ඇක්සස් පද්ධතිය</small></center>", unsafe_allow_html=True)
