"""VO script for dg_0202_surfaces_tangent_normal (183.5s, 11 cues)."""

VO_SEGMENTS = [
    (1.0, "Rời khỏi sợi dây một chiều, hãy bước lên thế giới hai chiều của các bề mặt cong, nơi mỗi điểm được định vị bằng hai tham số u và v."),
    (16.0, "Tham số hóa bề mặt chính là cách ta trải một tấm lưới tọa độ phẳng hai chiều rồi uốn cong nó một cách trơn tru vào không gian ba chiều."),
    (37.5, "Nhưng không phải mọi cách uốn đều đẹp. Để bề mặt không bị nhăn nhúm, gấp nếp hay tạo đỉnh nhọn, hai vector tiếp tuyến r u và r v phải độc lập tuyến tính."),
    (54.0, "Khi tích có hướng r u nhân r v khác không, bề mặt được gọi là chính quy. Ngược lại, tại đỉnh nón nơi tích này bằng không, ta gặp một điểm kỳ dị."),
    (74.0, "Tại mọi điểm chính quy, hai vector r u và r v căng ra mặt phẳng tiếp tuyến, mặt phẳng phẳng nhất ôm sát bề mặt tại điểm đó."),
    (92.0, "Vuông góc hoàn toàn với mặt phẳng tiếp tuyến là vector pháp tuyến đơn vị n, xác định chiều hướng ra ngoài hay vào trong của bề mặt."),
    (111.0, "Trong thực hành, ta có hai cách mô tả bề mặt: phương trình tham số r theo u, v giúp sinh điểm dễ dàng để vẽ lưới."),
    (128.0, "Ngược lại, phương trình ẩn F bằng không giúp kiểm tra một điểm có nằm trên mặt hay không, và gradient của F cho ngay vector pháp tuyến."),
    (147.5, "Cuối cùng, hãy thử đẩy vector pháp tuyến đi một vòng quanh dải Mobius kỳ lạ."),
    (163.0, "Khi quay trở lại đúng điểm xuất phát sau ba trăm sáu mươi độ, vector pháp tuyến bị lật ngược hoàn toàn thành trừ n, chứng tỏ dải Mobius chỉ có một phía."),
    (175.0, "Tiếp tuyến, pháp tuyến và tính định hướng chính là bộ khung nền tảng để đo độ cong bề mặt ở chương tiếp theo."),
]
