import random

def mo_phong_rut_tat(so_luong_rut):
    """
    Mô phỏng việc rút tất từ ngăn kéo và kiểm tra có đôi tất cùng màu hay không.
    Ngăn kéo có: 5 đôi tất đen (10 chiếc), 5 đôi tất trắng (10 chiếc),
    và thêm 3 đôi tất xám (6 chiếc).
    """
    tat_trong_ngan_keo = ['đen'] * 10 + ['trắng'] * 10 + ['xám'] * 6

    # Trộn ngẫu nhiên các chiếc tất
    random.shuffle(tat_trong_ngan_keo)

    # Rút ra số lượng tất yêu cầu
    tat_da_rut = tat_trong_ngan_keo[:so_luong_rut]

    # Đếm số lượng tất theo màu
    dem_den = tat_da_rut.count('đen')
    dem_trang = tat_da_rut.count('trắng')
    dem_xam = tat_da_rut.count('xám')

    print(f"Bạn đã rút ra: {tat_da_rut}")
    print(f"Số tất đen: {dem_den}, Số tất trắng: {dem_trang}, Số tất xám: {dem_xam}")

    # Kiểm tra xem có đôi tất cùng màu hay không (ít nhất 2 chiếc cùng màu)
    if dem_den >= 2 or dem_trang >= 2 or dem_xam >= 2:
        print("=> Có ÍT NHẤT MỘT ĐÔI tất cùng màu!")
        return True
    else:
        print("=> Chưa chắc chắn có đôi tất cùng màu.")
        return False


print("--- Mô phỏng rút 2 chiếc tất ---")
mo_phong_rut_tat(2)  # Kết quả ngẫu nhiên: đôi khi trùng màu, đôi khi không

print("\n--- Mô phỏng rút 4 chiếc tất ---")
# Theo nguyên lý Dirichlet: với 3 màu tất, chỉ cần rút 4 chiếc là CHẮC CHẮN có đôi cùng màu
mo_phong_rut_tat(4)
mo_phong_rut_tat(4)
mo_phong_rut_tat(4)



#bài 3.3.2 
import math

def toi_thieu_trong_mot_chuong(n_do_vat, m_chuong):
    """
    Trả về số lượng tối thiểu chắc chắn có trong cùng 1 'chuồng' theo Dirichlet:
    ceil(n_do_vat / m_chuong).
    """
    if m_chuong <= 0:
        raise ValueError("Số chuồng phải > 0.")
    return math.ceil(n_do_vat / m_chuong)

def so_luong_lay_ra_de_chac_it_nhat_t_cung_loai(k_loai, t_muc_tieu):
    """
    Bài toán ngược (phiên bản kinh điển): để chắc chắn có ít nhất t vật cùng loại
    khi có k loại, cần lấy tối thiểu (t-1)*k + 1.
    """
    if k_loai <= 0 or t_muc_tieu <= 0:
        raise ValueError("k_loai và t_muc_tieu phải > 0.")
    return (t_muc_tieu - 1) * k_loai + 1

# 1) 400 học sinh, 365 ngày
print("Bài 1:", toi_thieu_trong_mot_chuong(400, 365))  # -> 2

# 2) 200 kẹo, 3 túi
print("Bài 2:", toi_thieu_trong_mot_chuong(200, 3))    # -> 67

# 3) 100 bóng, 5 màu, muốn chắc chắn có ≥ 20 bóng cùng màu
# (chỉ cần công thức ngược; tổng 100 không ảnh hưởng tới con số đảm bảo)
print("Bài 3:", so_luong_lay_ra_de_chac_it_nhat_t_cung_loai(5, 20))  # -> 96