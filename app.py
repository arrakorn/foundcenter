import streamlit as st
import pandas as pd
from datetime import datetime
import time

# --- ตั้งค่าหน้าเว็บ (Page Config) ---
st.set_page_config(
    page_title="Lost & Found Center",
    page_icon="🔍",
    layout="centered"
)

# --- ส่วนของการตกแต่ง CSS (Theme: ฟ้า-ขาว) ---
st.markdown("""
    <style>
    /* เปลี่ยนสีพื้นหลังหลัก */
    .stApp {
        background-color: #f4f9ff;
    }
    
    /* ปรับแต่ง Header */
    h1, h2, h3 {
        color: #0056b3;
        font-family: 'Prompt', sans-serif;
    }
    
    /* ปรับแต่งปุ่มกด (Button) */
    div.stButton > button {
        background-color: #007bff;
        color: white;
        border-radius: 20px;
        border: none;
        padding: 10px 24px;
        font-weight: bold;
        transition: 0.3s;
    }
    div.stButton > button:hover {
        background-color: #0056b3;
        border: 1px solid #0056b3;
        color: white;
    }
    
    /* Card สำหรับแสดงรายการ */
    .item-card {
        background-color: white;
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        margin-bottom: 15px;
        border-left: 5px solid #007bff;
    }
    
    .status-lost {
        color: #dc3545;
        font-weight: bold;
        background-color: #ffeef0;
        padding: 2px 8px;
        border-radius: 5px;
        font-size: 0.8rem;
    }
    
    .status-found {
        color: #28a745;
        font-weight: bold;
        background-color: #e6f9e9;
        padding: 2px 8px;
        border-radius: 5px;
        font-size: 0.8rem;
    }
    </style>
    """, unsafe_allow_html=True)

# --- จำลองฐานข้อมูล (Session State) ---
# ในการใช้งานจริงควรเปลี่ยนเป็น SQLite หรือ Google Sheets
if 'data' not in st.session_state:
    st.session_state['data'] = pd.DataFrame([
        {
            "id": 1, "type": "ของหาย (Lost)", "item": "iPhone 13 สีขาว", 
            "location": "ห้องสมุด ชั้น 2", "desc": "เคสใส มีสติ๊กเกอร์แมว", 
            "contact": "081-111-1111", "date": "2023-10-25"
        },
        {
            "id": 2, "type": "เก็บได้ (Found)", "item": "กุญแจรถ Honda", 
            "location": "โรงอาหาร", "desc": "พวงกุญแจโดเรมอน", 
            "contact": "Line: found_hub", "date": "2023-10-26"
        }
    ])

# --- ฟังก์ชันหลักของ App ---
def main():
    # Sidebar เมนู
    with st.sidebar:
        st.image("https://cdn-icons-png.flaticon.com/512/6124/6124996.png", width=100)
        st.title("เมนูหลัก")
        menu = st.radio("", ["🏠 หน้าหลัก (รายการ)", "📝 แจ้งเรื่องใหม่", "ℹ️ เกี่ยวกับเรา"])
        
        st.info("💡 พื้นที่ส่วนกลางสำหรับช่วยเหลือกัน")

    # ส่วนเนื้อหาหลัก
    if menu == "🏠 หน้าหลัก (รายการ)":
        render_home()
    elif menu == "📝 แจ้งเรื่องใหม่":
        render_form()
    elif menu == "ℹ️ เกี่ยวกับเรา":
        render_about()

# --- หน้า 1: แสดงรายการ (Home) ---
def render_home():
    st.title("🔍 ศูนย์รวมแจ้งของหาย-เก็บได้")
    st.write("ร่วมด้วยช่วยกัน ตามหาของหายและส่งคืนเจ้าของ")
    
    # Filter
    col1, col2 = st.columns([2, 1])
    with col1:
        search_query = st.text_input("ค้นหา (ชื่อของ/สถานที่)", placeholder="พิมพ์เพื่อค้นหา...")
    with col2:
        filter_type = st.selectbox("เลือกดูประเภท", ["ทั้งหมด", "ของหาย (Lost)", "เก็บได้ (Found)"])

    # การดึงข้อมูลและกรอง
    df = st.session_state['data']
    
    if filter_type != "ทั้งหมด":
        df = df[df['type'] == filter_type]
    
    if search_query:
        df = df[df['item'].str.contains(search_query, case=False) | df['location'].str.contains(search_query, case=False)]

    # แสดงผลแบบ Card
    st.markdown("---")
    if df.empty:
        st.warning("ไม่พบข้อมูลที่ค้นหา")
    else:
        # เรียงลำดับจากใหม่ไปเก่า
        for index, row in df.iloc[::-1].iterrows():
            status_class = "status-lost" if "Lost" in row['type'] else "status-found"
            icon = "🔴" if "Lost" in row['type'] else "🟢"
            
            st.markdown(f"""
            <div class="item-card">
                <div style="display:flex; justify-content:space-between;">
                    <span class="{status_class}">{icon} {row['type']}</span>
                    <small style="color:gray;">{row['date']}</small>
                </div>
                <h3 style="margin-top:10px; color:#007bff;">{row['item']}</h3>
                <p><strong>📍 สถานที่:</strong> {row['location']}</p>
                <p><strong>📝 รายละเอียด:</strong> {row['desc']}</p>
                <hr style="margin: 10px 0; border-top: 1px solid #eee;">
                <p style="text-align:right;"><strong>📞 ติดต่อ:</strong> {row['contact']}</p>
            </div>
            """, unsafe_allow_html=True)

# --- หน้า 2: แบบฟอร์มแจ้งเรื่อง (Form) ---
def render_form():
    st.title("📝 แจ้งข้อมูลของหาย / เก็บได้")
    
    with st.form("report_form", clear_on_submit=True):
        col1, col2 = st.columns(2)
        with col1:
            r_type = st.selectbox("ประเภทการแจ้ง", ["ของหาย (Lost)", "เก็บได้ (Found)"])
            r_item = st.text_input("ชื่อสิ่งของ *", placeholder="เช่น กระเป๋าสตางค์, iPhone")
        with col2:
            r_date = st.date_input("วันที่ (หาย/เจอ)", datetime.now())
            r_location = st.text_input("สถานที่ *", placeholder="เช่น หน้าตึก 3, โรงอาหาร")
            
        r_desc = st.text_area("รายละเอียดเพิ่มเติม", placeholder="สี, ตำหนิ, ลักษณะเด่น...")
        r_contact = st.text_input("ช่องทางติดต่อกลับ *", placeholder="เบอร์โทร หรือ Line ID")
        
        submitted = st.form_submit_button("บันทึกข้อมูล")
        
        if submitted:
            if not r_item or not r_location or not r_contact:
                st.error("กรุณากรอกข้อมูลที่มีเครื่องหมาย * ให้ครบถ้วน")
            else:
                # บันทึกลง Session State (Dataframe)
                new_data = {
                    "id": len(st.session_state['data']) + 1,
                    "type": r_type,
                    "item": r_item,
                    "location": r_location,
                    "desc": r_desc,
                    "contact": r_contact,
                    "date": r_date.strftime("%Y-%m-%d")
                }
                st.session_state['data'] = pd.concat([st.session_state['data'], pd.DataFrame([new_data])], ignore_index=True)
                
                st.success("✅ บันทึกข้อมูลเรียบร้อยแล้ว!")
                time.sleep(1)
                st.rerun() # รีเฟรชหน้าเพื่อเคลียร์ฟอร์ม

# --- หน้า 3: เกี่ยวกับ (About) ---
def render_about():
    st.title("ℹ️ เกี่ยวกับเรา")
    st.markdown("""
    **Lost & Found Hub** เป็นระบบศูนย์กลางสำหรับแจ้งของหายและของที่เก็บได้
    
    พัฒนาโดยใช้ภาษา **Python** และเฟรมเวิร์ก **Streamlit**
    
    ### วิธีใช้งาน
    1. **เมนูหน้าหลัก:** เพื่อดูรายการของที่หายหรือมีคนเก็บได้
    2. **เมนูแจ้งเรื่องใหม่:** หากคุณทำของหาย หรือเก็บของได้ ให้มาแจ้งที่นี่
    """)

if __name__ == "__main__":
    main()
