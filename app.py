# ============================================================
# PROJECT THỰC HÀNH PYTHON
# QUẢN LÝ ĐIỂM SINH VIÊN VÀ TẠO WEB APP
# Người tạo: Trần Trọng Phúc Tri - MSSV: 052208002280
# Chạy ứng dụng: streamlit run app.py
# ============================================================

import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

# #1. TẠO DATAFRAME
# Bộ dữ liệu minh họa gồm 10 sinh viên.
data = {
    "Ho_ten": ["An", "Bình", "Chi", "Dũng", "Hà",
               "Lan", "Minh", "Nam", "Phúc", "Trang"],
    "Chuyen_can": [9.0, 8.5, 7.5, 9.5, 8.0, 7.0, 9.0, 8.0, 8.5, 9.5],
    "Giua_ky":    [8.0, 9.0, 7.0, 8.5, 7.5, 6.5, 9.0, 7.0, 8.0, 9.5],
    "Cuoi_ky":    [8.5, 8.0, 6.5, 9.0, 7.0, 6.0, 8.5, 7.5, 8.0, 9.0]
}
df = pd.DataFrame(data)

# #2. TÍNH ĐIỂM TỔNG KẾT
# Tổng kết = 20% * Chuyên cần + 30% * Giữa kỳ + 50% * Cuối kỳ
df["Tong_ket"] = (
    0.20 * df["Chuyen_can"]
    + 0.30 * df["Giua_ky"]
    + 0.50 * df["Cuoi_ky"]
).round(2)

# #3. XẾP LOẠI SINH VIÊN
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# CẤU HÌNH GIAO DIỆN
st.set_page_config(
    page_title="Quản lý điểm sinh viên",
    page_icon="📚",
    layout="wide"
)

st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
st.write("Ứng dụng tính điểm tổng kết, xếp loại và thống kê kết quả học tập.")

# #4. HIỂN THỊ BẢNG ĐIỂM
st.subheader("1. Bảng điểm của 10 sinh viên")
bang_hien_thi = df.rename(columns={
    "Ho_ten": "Họ tên",
    "Chuyen_can": "Chuyên cần",
    "Giua_ky": "Giữa kỳ",
    "Cuoi_ky": "Cuối kỳ",
    "Tong_ket": "Tổng kết",
    "Xep_loai": "Xếp loại"
})
st.dataframe(bang_hien_thi, use_container_width=True, hide_index=True)

# #5. THỐNG KÊ
st.subheader("2. Thống kê kết quả học tập")
diem_trung_binh = df["Tong_ket"].mean()
sv_cao_nhat = df.loc[df["Tong_ket"].idxmax()]
sv_thap_nhat = df.loc[df["Tong_ket"].idxmin()]
so_sv_dat = int((df["Tong_ket"] >= 5).sum())

cot1, cot2, cot3, cot4 = st.columns(4)
cot1.metric("Điểm trung bình lớp", f"{diem_trung_binh:.2f}")
cot2.metric("Điểm cao nhất", f"{sv_cao_nhat['Tong_ket']:.2f}",
            str(sv_cao_nhat["Ho_ten"]))
cot3.metric("Điểm thấp nhất", f"{sv_thap_nhat['Tong_ket']:.2f}",
            str(sv_thap_nhat["Ho_ten"]))
cot4.metric("Số sinh viên đạt", f"{so_sv_dat}/10")

# #6. SELECTBOX TRA CỨU SINH VIÊN
st.subheader("3. Tra cứu thông tin sinh viên")
ten_chon = st.selectbox("Chọn một sinh viên:", df["Ho_ten"].tolist())
sinh_vien = df[df["Ho_ten"] == ten_chon].iloc[0]

st.write(f"**Thông tin điểm của sinh viên: {ten_chon}**")
c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Chuyên cần", f"{sinh_vien['Chuyen_can']:.1f}")
c2.metric("Giữa kỳ", f"{sinh_vien['Giua_ky']:.1f}")
c3.metric("Cuối kỳ", f"{sinh_vien['Cuoi_ky']:.1f}")
c4.metric("Tổng kết", f"{sinh_vien['Tong_ket']:.2f}")
c5.metric("Xếp loại", str(sinh_vien["Xep_loai"]))

# #7. BIỂU ĐỒ CỘT ĐIỂM TỔNG KẾT
st.subheader("4. Biểu đồ điểm tổng kết của 10 sinh viên")
fig, ax = plt.subplots(figsize=(10, 4.8))
bars = ax.bar(df["Ho_ten"], df["Tong_ket"])
ax.set_title("ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN")
ax.set_xlabel("Họ và tên sinh viên")
ax.set_ylabel("Điểm tổng kết")
ax.set_ylim(0, 10)
ax.grid(axis="y", linestyle="--", alpha=0.3)

for bar, diem in zip(bars, df["Tong_ket"]):
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 0.08,
        f"{diem:.2f}",
        ha="center",
        va="bottom",
        fontsize=8
    )

fig.tight_layout()
st.pyplot(fig)
plt.close(fig)

# #8. THÔNG TIN NGƯỜI TẠO ỨNG DỤNG
st.divider()
st.caption("Người tạo ứng dụng: Trần Trọng Phúc Tri | MSSV: 052208002280")
