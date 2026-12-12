"""VO script for dg_0203_implicit_surfaces_gaussian_splatting (183.5s, 11 cues)."""

VO_SEGMENTS = [
    (1.0, "Trong đồ họa máy tính và trí tuệ nhân tạo ba chiều hiện đại, bề mặt không còn chỉ là lưới tam giác, mà được biểu diễn bằng hàm khoảng cách có dấu SDF."),
    (16.0, "Hàm SDF đo khoảng cách từ mỗi điểm tới bề mặt: mang dấu âm ở bên trong, dương ở bên ngoài, và bằng đúng không ngay trên bề mặt."),
    (37.5, "Để SDF phản ánh khoảng cách thực, nó phải thỏa mãn phương trình Eikonal: độ dài vector gradient luôn bằng một."),
    (54.0, "Nhờ vậy, ta không cần lưới đa giác mà vẫn biết ngay hướng pháp tuyến của bề mặt tại mọi điểm: đó chính là vector gradient của hàm SDF."),
    (74.0, "Nhưng làm sao dựng ảnh từ hàm ẩn? Kiến trúc NeuS biến giá trị SDF bằng không thành một đỉnh mật độ thể tích sắc nét dọc theo tia nhìn camera."),
    (92.0, "Khi tia sáng đi qua ranh giới SDF bằng không, trọng số tích phân đạt cực đại, giúp tái tạo bề mặt ba chiều mượt mà từ ảnh chụp hai chiều."),
    (111.0, "Một bước tiến bùng nổ khác là 3D Gaussian Splatting: thay vì dùng hàm ẩn liên tục, ta phủ bề mặt bằng hàng triệu elipxôit Gaussian."),
    (128.0, "Mỗi elipxôit được xoay và ép dẹt theo đúng mặt phẳng tiếp tuyến địa phương, giúp dựng hình thời gian thực với tốc độ cực cao."),
    (147.5, "Nhìn lại toàn bộ tiến hóa từ lưới tam giác cổ điển, bề mặt ẩn NeuS cho tới Gaussian Splatting hiện đại."),
    (163.0, "Dù công cụ tính toán thay đổi, mọi phương pháp đều xoay quanh hai khái niệm kinh điển của hình học vi phân: mặt phẳng tiếp tuyến và vector pháp tuyến."),
    (175.0, "Nắm vững ngôn ngữ tiếp tuyến và pháp tuyến giúp bạn hiểu sâu bản chất của cả hình học thuần túy lẫn đồ họa AI ngày nay."),
]
