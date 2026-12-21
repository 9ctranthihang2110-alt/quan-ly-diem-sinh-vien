
# ==========================================
# QUẢN LÝ ĐIỂM SINH VIÊN
# Web App sử dụng Streamlit
# ==========================================

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 1. TẠO DỮ LIỆU 10 SINH VIÊN

data = {
    'Ho_ten': [
        'Trần Minh An',
        'Trần Thị Kiều Hạ',
        'Trần Lê Bảo Chi',
        'Phan Thị Thùy Dung',
        'Phạm Phước Lộc',
        'Nguyễn Thị Vân Hiền',
        'Lê Đỗ Minh Trí',
        'Đặng Hữu Nam',
        'Phan Tấn Phúc',
        'Phạm Bảo Trang'
    ],

    'Chuyen_can': [8, 9, 5, 8, 4, 6, 8, 6, 7, 10],

    'Giua_ky': [7, 3, 9, 5, 7, 6, 9, 3, 7, 9],

    'Cuoi_ky': [8, 5, 7, 9, 8, 5, 9, 6, 8, 8]
}

df = pd.DataFrame(data)

# Đánh số thứ tự từ 1 đến 10
df.index = range(1, 11)
df.index.name = 'STT'


# 2. TÍNH ĐIỂM TỔNG KẾT

df['Tong_ket'] = (
    0.2 * df['Chuyen_can'] +
    0.3 * df['Giua_ky'] +
    0.5 * df['Cuoi_ky']
)


# 3. XẾP LOẠI SINH VIÊN

def xep_loai(diem):
    if diem >= 8.5:
        return 'Giỏi'
    elif diem >= 7.0:
        return 'Khá'
    elif diem >= 5.0:
        return 'Trung bình'
    else:
        return 'Yếu'

df['Xep_loai'] = df['Tong_ket'].apply(xep_loai)


# 4. GIAO DIỆN WEB APP

st.set_page_config(
    page_title='Quản lý điểm sinh viên',
    page_icon='📚',
    layout='wide'
)

st.title('📚 QUẢN LÝ ĐIỂM SINH VIÊN')

st.write(
    'Ứng dụng quản lý điểm, xếp loại và thống kê '
    'kết quả học tập của 10 sinh viên.'
)

st.divider()


# 5. HIỂN THỊ BẢNG ĐIỂM

st.subheader('📋 Bảng điểm của 10 sinh viên')

bang_diem = df.rename(columns={
    'Ho_ten': 'Họ và tên',
    'Chuyen_can': 'Chuyên cần',
    'Giua_ky': 'Giữa kỳ',
    'Cuoi_ky': 'Cuối kỳ',
    'Tong_ket': 'Tổng kết',
    'Xep_loai': 'Xếp loại'
})

st.dataframe(
    bang_diem.style.format({
        'Tổng kết': '{:.2f}'
    }),
    use_container_width=True
)


# 6. THỐNG KÊ KẾT QUẢ HỌC TẬP

st.subheader('📊 Thống kê kết quả học tập')

diem_trung_binh = df['Tong_ket'].mean()

sv_cao_nhat = df.loc[df['Tong_ket'].idxmax()]

sv_thap_nhat = df.loc[df['Tong_ket'].idxmin()]

so_sv_dat = (df['Tong_ket'] >= 5).sum()

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    'Điểm trung bình',
    f'{diem_trung_binh:.2f}'
)

col2.metric(
    'Điểm cao nhất',
    f'{sv_cao_nhat["Tong_ket"]:.2f}'
)

col3.metric(
    'Điểm thấp nhất',
    f'{sv_thap_nhat["Tong_ket"]:.2f}'
)

col4.metric(
    'Số sinh viên đạt',
    f'{so_sv_dat}/10'
)

st.write(
    f'**Sinh viên có điểm cao nhất:** '
    f'{sv_cao_nhat["Ho_ten"]} '
    f'({sv_cao_nhat["Tong_ket"]:.2f} điểm)'
)

st.write(
    f'**Sinh viên có điểm thấp nhất:** '
    f'{sv_thap_nhat["Ho_ten"]} '
    f'({sv_thap_nhat["Tong_ket"]:.2f} điểm)'
)

st.divider()


# 7. TRA CỨU ĐIỂM SINH VIÊN BẰNG SELECTBOX

st.subheader('🔎 Tra cứu thông tin sinh viên')

ten_sv = st.selectbox(
    'Chọn họ và tên sinh viên:',
    df['Ho_ten'].tolist()
)

sv = df[df['Ho_ten'] == ten_sv].iloc[0]

st.write(f'### Thông tin: {ten_sv}')

col1, col2 = st.columns(2)

with col1:
    st.write(f'**Điểm chuyên cần:** {sv["Chuyen_can"]}')
    st.write(f'**Điểm giữa kỳ:** {sv["Giua_ky"]}')
    st.write(f'**Điểm cuối kỳ:** {sv["Cuoi_ky"]}')

with col2:
    st.write(f'**Điểm tổng kết:** {sv["Tong_ket"]:.2f}')
    st.write(f'**Xếp loại:** {sv["Xep_loai"]}')

st.divider()


# 8. TRỰC QUAN HÓA BẰNG BIỂU ĐỒ THANH NGANG

st.subheader('📈 Biểu đồ điểm tổng kết của 10 sinh viên')

fig, ax = plt.subplots(figsize=(12, 7))

ax.barh(
    df['Ho_ten'],
    df['Tong_ket']
)

ax.set_title(
    'BIỂU ĐỒ ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN',
    fontsize=14,
    fontweight='bold'
)

ax.set_xlabel('Điểm tổng kết', fontsize=12)
ax.set_ylabel('Họ và tên sinh viên', fontsize=12)

ax.set_xlim(0, 10)

# Đưa sinh viên đầu tiên lên trên cùng
ax.invert_yaxis()

# Hiển thị điểm ở cuối mỗi thanh
for i, diem in enumerate(df['Tong_ket']):
    ax.text(
        diem + 0.1,
        i,
        f'{diem:.2f}',
        va='center',
        fontsize=10
    )

ax.grid(
    axis='x',
    linestyle='--',
    alpha=0.5
)

plt.tight_layout()

st.pyplot(fig)

plt.close(fig)


# 9. THÔNG TIN NGƯỜI TẠO ỨNG DỤNG

st.divider()

st.caption('Người thực hiện: Trần Thị Hằng')
st.caption('MSSV: [ĐIỀN MÃ SỐ SINH VIÊN]')
