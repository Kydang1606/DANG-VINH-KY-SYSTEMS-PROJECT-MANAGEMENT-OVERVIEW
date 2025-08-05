import streamlit as st
import pandas as pd
import datetime

st.set_page_config(page_title="Dashboard Công Việc", layout="wide")

st.title("📊 Dashboard Tổng Quan Công Việc")

# --- Sidebar ---
st.sidebar.header("📁 Bộ lọc")
st.sidebar.markdown("---")
selected_year = st.sidebar.selectbox("Chọn năm làm việc:", [2023, 2024, 2025], index=2)
selected_month = st.sidebar.selectbox("Chọn tháng:", list(range(1, 13)))

# --- Tabs ---
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "Tổng Quan",
    "Dự Án",
    "Giờ Làm Việc",
    "Quản Lý Chất Lượng (QMS)",
    "Hệ Thống & Tài Liệu"
])

# --- Tab 1: Tổng Quan ---
with tab1:
    st.subheader("🧭 Tổng Quan Các Mảng Công Việc")
    col1, col2, col3 = st.columns(3)
    col1.metric("Dự án đang triển khai", 3)
    col2.metric("Báo cáo đã xuất", 18)
    col3.metric("Tỷ lệ hoàn thành QMS", "72%")
    
    st.markdown("---")
    st.info("✅ Mốc tiếp theo: Nghiệm thu Dự án A vào 15/08/2025")

# --- Tab 2: Dự Án ---
with tab2:
    st.subheader("📦 Quản Lý Dự Án")
    df_projects = pd.DataFrame({
        "Dự án": ["A_Yacht", "B_Mold", "C_Repair"],
        "Trạng thái": ["Đang thực hiện", "Hoàn thành", "Chờ nghiệm thu"],
        "Tiến độ (%)": [75, 100, 60],
        "Ghi chú": ["Chờ vật tư cuối", "Đã bàn giao", "Kiểm tra cuối"]
    })
    st.dataframe(df_projects, use_container_width=True)

# --- Tab 3: Giờ Làm Việc ---
with tab3:
    st.subheader("⏱️ Theo Dõi Giờ Làm Việc")
    uploaded_file = st.file_uploader("Tải lên file dữ liệu giờ làm (Excel)", type=["xlsx"])
    if uploaded_file:
        df_hours = pd.read_excel(uploaded_file)
        st.success("Đã tải dữ liệu thành công")
        if 'Date' in df_hours.columns:
            df_hours['Date'] = pd.to_datetime(df_hours['Date'])
            df_hours['Month'] = df_hours['Date'].dt.month
            df_hours['Year'] = df_hours['Date'].dt.year
            filtered = df_hours[
                (df_hours['Year'] == selected_year) & (df_hours['Month'] == selected_month)
            ]
            st.write("### Tổng giờ theo Workcentre")
            st.bar_chart(filtered.groupby("Workcentre")["Hours"].sum())

# --- Tab 4: QMS ---
with tab4:
    st.subheader("🧪 Quản Lý Chất Lượng - QMS")
    st.markdown("### Danh sách công việc")
    qms_tasks = [
        "Xây dựng kế hoạch QAQC",
        "Soạn biểu mẫu kiểm tra",
        "Tổng hợp NCR quý",
        "Đào tạo nội bộ QA",
        "Kiểm soát bản vẽ kỹ thuật"
    ]
    for task in qms_tasks:
        st.checkbox(f"✅ {task}")

# --- Tab 5: Hệ Thống & Tài Liệu ---
with tab5:
    st.subheader("🗄️ Nền Tảng Vận Hành & Tài Liệu")
    system_status = pd.DataFrame({
        "Hệ thống": ["Google Drive", "PHEENIX", "Streamlit App"],
        "Vai trò": ["Lưu trữ & phân quyền", "ERP nội bộ", "Báo cáo thời gian"],
        "Tình trạng": ["Đã chuẩn hóa", "Đang hoạt động", "Beta"]
    })
    st.dataframe(system_status, use_container_width=True)
    
    st.markdown("### 📁 Tài liệu phổ biến")
    st.markdown("- Kế hoạch QAQC.docx")
    st.markdown("- Biểu mẫu nghiệm thu.xlsx")
    st.markdown("- Báo cáo tháng 07/2025.pdf")
