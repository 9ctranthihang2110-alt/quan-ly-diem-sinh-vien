
# QUẢN LÝ ĐIỂM SINH VIÊN
# Tạo Web App bằng Streamlit

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 1. Tạo dữ liệu sinh viên
data = {
    'Ho_ten': [
        'An', 'Binh', 'Chi', 'Dung', 'Ha',
        'Lan', 'Minh', 'Nam', 'Phuc', 'Trang'
    ],
    'Chuyen_can': [8, 9, 7, 8, 9, 6, 8, 7, 9, 10],
    'Giua_ky': [7, 8, 9, 8, 7, 6, 9, 8, 7, 9],
    'Cuoi_ky': [8, 9, 8, 9, 8, 7, 9, 8, 8, 9]
}

df = pd.DataFrame(data)

# 2. Tính điểm tổng kết
df['Tong_ket'] = (
    0.2 * df['Chuyen_can'] +
    0.3 * df['Giua_ky'] +
    0.5 * df['Cuoi_ky']
)

# 3. Xếp loại sinh viên
def xep_loai(diem):
    if diem >= 8.5:
        return 'Giỏi'
    elif diem >= 7:
        return 'Khá'
    elif diem >= 5:
        return 'Trung bình'
    else:
        return 'Yếu'

df['Xep_loai'] = df['Tong_ket'].apply(xep_loai)

# 4. Tiêu đề Web App
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
st.write("Ứng dụng quản lý và thống kê điểm học tập của sinh viên.")

st.divider()

# 5. Hiển thị bảng điểm
st.subheader("Bảng điểm của 10 sinh viên")

bang_diem = df.rename(columns={
    'Ho_ten': 'Họ tên',
    'Chuyen_can': 'Chuyên cần',
    'Giua_ky': 'Giữa kỳ',
    'Cuoi_ky': 'Cuối kỳ',
    'Tong_ket': 'Tổng kết',
    'Xep_loai': 'Xếp loại'
})

st.dataframe(bang_diem, use_container_width=True)

# 6. Thống kê điểm
st.subheader("Thống kê kết quả học tập")

diem_tb = df['Tong_ket'].mean()
sv_max = df.loc[df['Tong_ket'].idxmax()]
sv_min = df.loc[df['Tong_ket'].idxmin()]
so_sv_dat = (df['Tong_ket'] >= 5).sum()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Điểm trung bình", round(diem_tb, 2))
col2.metric("Điểm cao nhất", round(sv_max['Tong_ket'], 2))
col3.metric("Điểm thấp nhất", round(sv_min['Tong_ket'], 2))
col4.metric("Số sinh viên đạt", int(so_sv_dat))

st.write(
    f"**Sinh viên có điểm cao nhất:** {sv_max['Ho_ten']} "
    f"({sv_max['Tong_ket']:.2f} điểm)"
)

st.write(
    f"**Sinh viên có điểm thấp nhất:** {sv_min['Ho_ten']} "
    f"({sv_min['Tong_ket']:.2f} điểm)"
)

st.divider()

# 7. Chọn sinh viên bằng Selectbox
st.subheader("Tra cứu điểm sinh viên")

ten_sv = st.selectbox(
    "Chọn sinh viên:",
    df['Ho_ten']
)

sv = df[df['Ho_ten'] == ten_sv].iloc[0]

st.write(f"### Thông tin sinh viên: {ten_sv}")

col1, col2 = st.columns(2)

with col1:
    st.write(f"**Điểm chuyên cần:** {sv['Chuyen_can']}")
    st.write(f"**Điểm giữa kỳ:** {sv['Giua_ky']}")
    st.write(f"**Điểm cuối kỳ:** {sv['Cuoi_ky']}")

with col2:
    st.write(f"**Điểm tổng kết:** {sv['Tong_ket']:.2f}")
    st.write(f"**Xếp loại:** {sv['Xep_loai']}")

st.divider()

# 8. Biểu đồ cột điểm tổng kết
st.subheader("Biểu đồ điểm tổng kết của 10 sinh viên")

fig, ax = plt.subplots(figsize=(10, 5))

ax.bar(df['Ho_ten'], df['Tong_ket'])

ax.set_title("ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN")
ax.set_xlabel("Họ tên sinh viên")
ax.set_ylabel("Điểm tổng kết")
ax.set_ylim(0, 10)
ax.grid(axis='y', linestyle='--', alpha=0.5)

st.pyplot(fig)

plt.close(fig)

st.divider()

# 9. Thông tin người tạo ứng dụng
st.caption("Người thực hiện: Trần Thị Hằng")
st.caption("MSSV: 051308012720")
