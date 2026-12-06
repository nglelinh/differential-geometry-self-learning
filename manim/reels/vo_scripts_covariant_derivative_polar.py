"""Lời dẫn tiếng Việt cho reel covariant-derivative-polar (Bài 12: Liên kết và đạo hàm hiệp biến).

Mỗi đoạn: (khoá nhịp, giây bắt đầu, giây kết thúc cảnh, lời đọc). Mốc giây tính trên video ghép
public/videos/reels/covariant-derivative-polar.mp4 (dài 359.6 s), lấy từ _parts/cdp<k>_beats.json khi dựng
(+0,3 s để lời bắt đầu sau khi hình đổi). Chỉ gửi phần lời đọc cho TTS. Ký hiệu toán viết theo cách đọc.
Dùng với vo_gemini.py: synth_segment(text, wav) -> build_vo_track([(wav, start), ...], VIDEO_DURATION, out.m4a) -> mux().
Nếu một đoạn dài hơn cảnh của nó, kéo dài cảnh (PAD trong scene) và dựng lại, không tăng tốc giọng.
"""

SLUG = "covariant-derivative-polar"
VIDEO_DURATION = 359.6

SEGMENTS = [
    # --- cdp1
    ("h1", 0.3, 6.1, "Thử mang một mũi tên đi quanh một vòng tròn, và tuyệt đối không xoay nó."),
    ("h2", 6.4, 13.1, "Mũi tên không hề đổi. Nhưng nếu đọc nó theo toạ độ cực, hai con số V r và V theta lại thay đổi liên tục."),
    ("h3", 13.4, 18.9, "Vậy đạo hàm của mũi tên này bằng không, hay khác không?"),
    ("h4", 19.2, 26.1, "Cùng một chuyển động, mình nhìn bằng hai cách. Bên trái là mặt phẳng thật. Bên phải là không gian tham số r, theta."),
    ("h5", 26.4, 33.6, "Bên trái, mũi tên đứng yên. Bên phải, nó quay. Hai cách nhìn cho hai đạo hàm khác nhau."),
    ("h6", 33.9, 43.9, "Cái ta cần là đạo hàm đo trên chính hình học, gọi là đạo hàm hiệp biến. Thủ phạm gây nhiễu là khung cơ sở, nó đổi từ điểm này sang điểm khác."),
    # --- cdp2
    ("f1", 44.2, 49.4, "Đây là lưới toạ độ cực: các đường tròn r bằng hằng số, và các tia theta bằng hằng số."),
    ("f2", 49.7, 54.3, "Tại mỗi điểm có hai vector cơ sở. e r chỉ thẳng ra ngoài, dài đúng một."),
    ("f3", 54.6, 57.9, "e theta chỉ theo vòng tròn, và dài đúng bằng r."),
    ("f4", 58.2, 63.9, "Đi ra xa tâm, để ý e theta dài ra."),
    ("f5", 64.2, 71.4, "Còn khi đi vòng quanh, cả khung quay theo."),
    ("f6", 71.7, 77.9, "Viết ra toạ độ Đề các thì thấy rõ: hai vector cơ sở là hàm của r và theta."),
    ("f7", 78.2, 86.2, "Lưới cong, nên khung cơ sở đổi từ điểm này sang điểm khác."),
    # --- cdp3
    ("d1", 86.5, 94.2, "Đặt vector V tại điểm A. Viết V theo khung tại đó: V bằng V k nhân e k, lấy tổng theo k."),
    ("d2", 94.5, 100.2, "Dời sang điểm B. Thành phần của V đổi, mà khung bên dưới cũng đổi."),
    ("d3", 100.5, 105.4, "Mang bản sao của V tại A sang B. Hiệu giữa hai mũi tên chính là d V."),
    ("d4", 105.7, 112.1, "Theo quy tắc đạo hàm của tích, d V tách thành hai cạnh của một tam giác."),
    ("d5", 112.4, 118.4, "Cạnh xanh là phần do thành phần thay đổi. Cạnh hồng là phần do khung đổi hướng, gọi là số hạng hiệu chỉnh."),
    ("d6", 118.7, 125.9, "Giờ thu nhỏ bước đi. Tam giác co lại, nhưng tỉ số giữa cạnh hồng và bước đi thì tiến tới một số cố định."),
    ("d7", 126.2, 131.0, "Chia cho bước đi rồi lấy giới hạn, ta được đạo hàm."),
    # --- cdp4
    ("g1", 131.3, 137.7, "Vậy khung đổi bao nhiêu khi dời đi một chút? Mình đo từng hướng một."),
    ("g2", 138.0, 144.4, "Dời theo theta: e r quay, và phần thay đổi nằm dọc e theta, bằng một phần r lần e theta."),
    ("g3", 144.7, 151.1, "Vẫn dời theo theta: e theta quay vào trong, phần đổi là trừ r lần e r, hướng về tâm."),
    ("g4", 151.4, 157.8, "Dời theo r: e r giữ nguyên, không đổi gì."),
    ("g5", 158.1, 164.9, "Dời theo r: e theta chỉ dài ra, phần đổi là một phần r lần e theta."),
    ("g6", 165.2, 169.4, "Các hệ số đó là ký hiệu Christoffel. Toạ độ cực có tám hệ số."),
    ("g7", 169.7, 172.1, "Năm hệ số bằng không, gạch đi."),
    ("g8", 172.4, 178.6, "Còn lại ba: gamma r theta theta bằng trừ r, và gamma theta r theta bằng gamma theta theta r bằng một phần r."),
    ("g9", 178.9, 183.7, "Có thể xem gamma như biển chỉ đường, cho biết lưới toạ độ cong thế nào tại từng điểm."),
    # --- cdp5
    ("e1", 184.0, 190.2, "Ghép lại: thay đạo hàm của khung bằng gamma."),
    ("e2", 190.5, 196.4, "Chia cho d lambda, ta có công thức đạo hàm hiệp biến: đạo hàm thành phần, cộng số hạng gamma."),
    ("e3", 196.7, 202.8, "Thử một ví dụ: V bằng theta nhân e theta, đi trên vòng tròn r bằng hai, lấy theta làm tham số."),
    ("e4", 203.1, 206.3, "Mũi tên luôn tiếp xúc với vòng tròn, và dài dần."),
    ("e5", 206.6, 211.3, "Nhìn trong lưới, đạo hàm chỉ là không, một, tức là e theta."),
    ("e6", 211.6, 217.8, "Còn số hạng gamma: V r bằng không, và d r theo d theta bằng không, nên gần như mọi số hạng đều mất."),
    ("e7", 218.1, 222.7, "Chỉ còn gamma r theta theta nhân theta. Kết quả: e theta trừ r theta e r."),
    ("e8", 223.0, 228.5, "Trên hình, ngoài phần e theta còn một phần hướng vào tâm, lớn dần theo theta."),
    ("e9", 228.8, 236.0, "Kiểm tra bằng đạo hàm số trong toạ độ Đề các: hai kết quả khớp nhau."),
    ("e10", 236.3, 242.3, "Phần trừ r theta e r chính là độ cong của đường tròn theta."),
    # --- cdp6
    ("p1", 242.6, 247.6, "Quay lại mũi tên không xoay lúc đầu."),
    ("p2", 247.9, 253.7, "Mỗi thành phần gồm hai phần: phần thay đổi của con số, và phần gamma."),
    ("p3", 254.0, 262.7, "Hai phần luôn triệt tiêu nhau. Chấm vàng đứng yên ở số không."),
    ("p4", 263.0, 269.3, "Đạo hàm hiệp biến bằng không. Ta nói V được vận chuyển song song."),
    ("p5", 269.6, 275.5, "Đường thẳng cũng vậy: vận tốc của nó tự vận chuyển song song dọc chính nó. Đó là phương trình đường trắc địa."),
    ("p6", 275.8, 281.6, "Viết trong toạ độ cực, r vẫn tăng tốc, dù không có lực nào."),
    ("p7", 281.9, 288.9, "Số hạng gamma ở đây chính là lực ly tâm giả, sinh ra từ lưới cong."),
    # --- cdp7
    ("s1", 289.2, 293.4, "Giờ lên mặt cầu, nơi độ cong là thật."),
    ("s2", 293.7, 299.9, "Từ Bắc Cực, đi thẳng xuống Xích đạo. Mũi tên chỉ theo hướng đi."),
    ("s3", 300.2, 306.4, "Đi dọc Xích đạo một phần tư vòng. Mũi tên vẫn chỉ về phía Nam."),
    ("s4", 306.7, 313.8, "Rồi đi thẳng về Bắc Cực, không xoay mũi tên lần nào."),
    ("s5", 314.1, 318.8, "Về đúng chỗ cũ, mũi tên đã quay chín mươi độ."),
    ("s6", 319.1, 324.8, "Góc quay bằng diện tích tam giác chia cho R bình phương. Một phần tám mặt cầu, đúng pi phần hai."),
    ("s7", 325.1, 334.1, "Trên mặt phẳng thì mũi tên không quay. Độ lệch khi đi vòng kín chính là dấu hiệu của độ cong."),
    # --- cdp8
    ("z1", 334.4, 338.6, "Tóm lại: đạo hàm hiệp biến bằng đạo hàm thành phần cộng số hạng gamma."),
    ("z2", 338.9, 344.3, "Gamma đo lưới cong bao nhiêu. Đạo hàm hiệp biến bằng không là vận chuyển song song."),
    ("z3", 344.6, 350.8, "Câu đố cho bạn: đi một vòng quanh vĩ tuyến sáu mươi độ Bắc."),
    ("z4", 351.1, 359.6, "Mũi tên lệch bao nhiêu độ? Viết đáp án ở phần bình luận nhé."),
]


def vo_list():
    """[(text, start_sec), ...] cho bước lồng tiếng."""
    return [(t, s) for _, s, _, t in SEGMENTS]
