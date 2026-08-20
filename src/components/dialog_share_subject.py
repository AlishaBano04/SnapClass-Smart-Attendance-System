import streamlit as st
import segno
import io


@st.dialog("Share Class Link")
def share_subject_dialog(subject_name, subject_code):
    app_domain = "snapclass-main.streamlit.app"
    join_url = f"{app_domain}/?join-code={subject_code}"

    st.header(f"Share — {subject_name}")

    # Generate QR code
    qr = segno.make(join_url, error='h')
    out = io.BytesIO()
    qr.save(out, kind='png', scale=10, border=2)
    out.seek(0)   # ← THIS was the missing line causing the crash

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 🔗 Copy Link")
        st.code(join_url, language="text")

        st.markdown("### 🔑 Subject Code")
        st.code(subject_code, language="text")

        st.info("Share this link or code on WhatsApp, Email, or any group.")

    with col2:
        st.markdown("### 📷 Scan to Join")
        st.image(out.getvalue(), caption=f'QR Code — {subject_name}', use_container_width=True)