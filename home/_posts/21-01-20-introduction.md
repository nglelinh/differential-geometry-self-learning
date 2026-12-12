---
layout: post
title: introduction
order: 1
chapter: home
---

# Hình học Vi phân: Đo Độ cong Nội tại từ Mặt cong Cổ điển đến Không–Thời gian

Trong hình học Euclid phẳng mà chúng ta học ở phổ thông, tổng ba góc của một tam giác luôn bằng $$180^\circ$$, hai đường thẳng song song không bao giờ cắt nhau, và đường ngắn nhất nối hai điểm là đoạn thẳng. Thế nhưng ngay khi bước lên bề mặt cầu của Trái Đất, lên cánh tua-bin khí động học, lên mặt yên ngựa hay vào trường hấp dẫn quanh các thiên thể, **độ cong** làm thay đổi toàn bộ luật chơi của khoảng cách, góc và khái niệm "đi thẳng".

**Hình học Vi phân (Differential Geometry)** đặt sức mạnh của Giải tích và Đại số tuyến tính lên trên Hình học để trả lời một câu hỏi tưởng chừng bất khả thi: *Làm thế nào một sinh vật sống hoàn toàn bên trong một bề mặt hay một không gian cong nhiều chiều — không hề có đặc quyền bay ra chiều không gian bên ngoài để "nhìn xuống" — vẫn tự đo được chính xác thế giới của mình đang cong như thế nào?* Câu trả lời của Carl Friedrich Gauss và Bernhard Riemann không chỉ mở ra hình học đa tạp hiện đại mà còn trở thành ngôn ngữ toán học trực tiếp của Thuyết tương đối rộng, động học robot trên nhóm Lie và Học sâu hình học (*Geometric Deep Learning*).

<div class="content-box insight-box textbook-block" markdown="1">

**Tư tưởng hạt nhân xuyên suốt 10 chương.** Bước ngoặt vĩ đại nhất của môn học khởi đầu từ **Định lý Tuyệt diệu (*Theorema Egregium*)** của Gauss — khẳng định độ cong Gauss $$K = \kappa_1 \kappa_2$$ là một đại lượng hoàn toàn *nội tại* (chỉ phụ thuộc vào phép đo độ dài trên mặt) — và đạt tới đỉnh cao ở **Định lý Gauss–Bonnet**:

$$\iint_{M} K\,dA + \oint_{\partial M} \kappa_g\,ds = 2\pi\,\chi(M)$$

*Hiểu trực quan:* Định lý của Gauss giải thích vì sao bạn không thể bóc vỏ quả cam ($$K > 0$$) trải phẳng lên bàn ($$K = 0$$) mà không làm rách hoặc nhăn vỏ, và cũng giải thích vì sao chỉ cần uốn cong ngang một lát pizza mềm ($$\kappa_1 \neq 0$$) thì theo phương dọc lát bánh buộc phải duỗi thẳng ($$\kappa_2 = 0$$) để giữ nguyên $$K = \kappa_1\kappa_2 = 0$$, giúp mũi bánh không rủ xuống! Hơn thế nữa, trên một mặt đóng không biên như mặt cầu, dù bạn bóp méo hình dáng mặt cầu thành quả bầu dục lồi lõm thế nào đi nữa, tích phân tổng độ cong $$\iint_M K\,dA$$ trên toàn mặt vẫn luôn khóa chặt vào hằng số tô-pô bất biến $$2\pi\chi(S^2) = 4\pi$$.

</div>

<figure class="textbook-figure" style="margin: 1.6rem 0; text-align: center;">
  <img src="{{ site.baseurl }}/img/home/intro_concept.svg" alt="Ba thế giới độ cong Gauss K dương, bằng không và âm cùng tổng ba góc của tam giác trắc địa" style="max-width: 100%; height: auto; display: block; margin: 0 auto;">
  <figcaption style="margin-top: 0.6rem; font-size: 0.92rem; color: #475569; font-style: italic;">
    Ba thế giới hình học phân định bởi độ cong nội tại Gauss \(K\): (1) Trên mặt cầu (\(K > 0\)), các đường trắc địa hội tụ làm tam giác phình ra với \(\alpha + \beta + \gamma > 180^\circ\); (2) Trên mặt trụ / lát pizza uốn cong (\(K = 0\)), mặt vẫn đẳng cự cục bộ với mặt phẳng nên \(\alpha + \beta + \gamma = 180^\circ\); (3) Trên mặt yên ngựa hyperbolic (\(K < 0\)), các đường trắc địa tỏa rộng làm \(\alpha + \beta + \gamma < 180^\circ\).
  </figcaption>
</figure>

## Bốn chặng phát triển tư tưởng của khóa học

Khóa học gồm **10 chương (37 bài giảng tiếng Việt và 10 bài chuyên đề song ngữ Việt – Anh về các tiến bộ nghiên cứu 2022–2026)**, dẫn dắt người học đi từng bước từ hình học cụ thể trong $$\mathbb{R}^3$$ đến đa tạp trừu tượng $$n$$ chiều:

1. **Chặng I · Chương 00–02 — Công cụ Nền tảng, Đường cong và Bề mặt (13 bài):** Ôn tập không gian đối ngẫu (covector), vi phân đa biến và tô-pô; khảo sát đường cong tham số hóa theo độ dài cung, trường mục tiêu động **Frenet–Serret** (độ cong $$\kappa$$ và độ xoắn $$\tau$$) cùng cách mô tả bề mặt chính quy bằng bản đồ tọa độ địa phương.
2. **Chặng II · Chương 03–04 — Hai Dạng Cơ bản và Hình học Nội tại Gauss (6 bài):** Dạng cơ bản thứ nhất (metric đo độ dài, góc, diện tích), dạng cơ bản thứ hai và ánh xạ Weingarten/Gauss; chứng minh **Theorema Egregium** và xây dựng phương trình **đường trắc địa** (*geodesics*) như quỹ đạo "đi thẳng nhất" trên mặt cong.
3. **Chặng III · Chương 05–07 — Đa tạp Trơn, Liên kết và Hình học Riemann (8 bài):** Dạng vi phân bậc $$k$$, tích ngoài và đạo hàm ngoài $$d$$; trường tensor, ký hiệu Christoffel, **liên kết affine và đạo hàm hiệp biến** để dịch chuyển song song vector giữa hai điểm khác nhau; **tensor độ cong Riemann**, độ cong thiết diện và độ cong Ricci.
4. **Chặng IV · Chương 08–09 — Nhóm Lie, Không–Thời gian và Hình học Đời sống / AI (10 bài):** Nhóm đối xứng liên tục và đại số Lie ($$SO(3), SE(3)$$), hình học không–thời gian Minkowski/Lorentz trong thuyết tương đối rộng, cùng loạt bài trực quan về Định lý Pizza, đường bay đại vòng, màng xà phòng cực tiểu và Hình học thông tin.

## Điều kiện đầu vào và lộ trình học cá nhân hóa

**Kiến thức cần biết trước:** Giải tích nhiều biến (đạo hàm riêng, quy tắc chuỗi, ma trận Jacobi, định lý hàm ngược) và Đại số tuyến tính (không gian vector, trị riêng, dạng toàn phương đối xứng). Toàn bộ nền tảng này — đặc biệt là khái niệm covector và tập mở tô-pô — được giảng lại có hệ thống tại [Chương 00]({{ site.baseurl }}/contents/vi/chapter00/) (6 bài).

| Đối tượng người học | Lộ trình đề xuất | Trọng tâm cốt lõi cần nắm vững |
|---|---|---|
| **Sinh viên Toán & Vật lý Lý thuyết** | Học tuần tự **Chương 00 $$\rightarrow$$ Chương 08**, đọc mở rộng Chương 09 | Khung Frenet, hai dạng cơ bản, [Theorema Egregium]({{ site.baseurl }}/contents/vi/chapter04/lecture-08-gauss-map-theorema-egregium/), dạng vi phân, đạo hàm hiệp biến, [Độ cong Riemann]({{ site.baseurl }}/contents/vi/chapter07/lecture-13-riemann-curvature/) và [Không–thời gian]({{ site.baseurl }}/contents/vi/chapter08/lecture-16-spacetime-geometry/) |
| **Kỹ sư Đồ họa 3D, Thị giác Máy tính, Robot & AI** | Chương 00–04 $$\rightarrow$$ Chương 07–08 $$\rightarrow$$ Chuỗi bài *Ứng dụng hiện đại 2022–2026* | Biểu diễn mặt ẩn SDF & Gaussian Splatting, độ cong rời rạc trên lưới/đồ thị, tối ưu trên đa tạp (Riemannian Adam / Geoopt), mạng đẳng biến và động học robot trên $$SE(3)$$ |
| **Người tự học yêu thích trực giác Hình học** | Đọc trước [Chương 09]({{ site.baseurl }}/contents/vi/chapter09/) để lấy cảm hứng $$\rightarrow$$ quay lại Chương 01–04 | [Định lý Pizza]({{ site.baseurl }}/contents/vi/chapter09/lecture-17-pizza-theorem/), đường bay quốc tế theo cung tròn lớn, bong bóng xà phòng cực tiểu và trực giác không gian cong |

## Vị trí trên Bản đồ Toán học và Kết nối Liên ngành

<figure class="textbook-figure" style="margin: 1.6rem 0; text-align: center;">
  <img src="{{ site.baseurl }}/img/home/intro_math_map.svg" alt="Bản đồ nhận thức Hình học vi phân và giao lộ sang Tô-pô đại số, Hình học symplectic, Lý thuyết biểu diễn Lie và Hình học thông tin" style="max-width: 100%; height: auto; display: block; margin: 0 auto;">
  <figcaption style="margin-top: 0.6rem; font-size: 0.92rem; color: #475569; font-style: italic;">
    Hình học vi phân kết tinh công cụ của Giải tích, Đại số tuyến tính, Tô-pô và Phương trình vi phân, đồng thời mở ra Hình học symplectic, Lý thuyết nhóm Lie, Tối ưu trên đa tạp và Hình học thông tin.
  </figcaption>
</figure>

### Mở rộng sang các ngành Toán học hiện đại
- **Tô-pô vi phân và Lý thuyết lớp đặc trưng (*Differential Topology & Characteristic Classes*):** Định lý Gauss–Bonnet trên mặt 2 chiều được tổng quát hóa lên đa tạp chiều chẵn bất kỳ qua đối đồng điều de Rham và **lý thuyết Chern–Weil** (các lớp Chern, Pontryagin, Euler) — chứng minh rằng các phép tính đạo hàm độ cong cục bộ bị ràng buộc chặt chẽ bởi cấu trúc lỗ hổng tô-pô toàn cục.
- **Lý thuyết nhóm Lie và Lý thuyết biểu diễn (*Lie Theory & Representation Theory*):** Một nhóm Lie vừa là đa tạp khả vi vừa là nhóm đại số; việc lấy không gian tiếp xúc tại phần tử đơn vị biến nhóm đối xứng cong phi tuyến thành *đại số Lie* tuyến tính với phép ngoặc $$[X, Y]$$, làm nền tảng cho Định lý Noether (mỗi đối xứng liên tục sinh ra một định luật bảo toàn vật lý) và Mô hình Chuẩn của vật lý hạt.
- **Hình học Symplectic (*Symplectic Geometry*):** Nếu thay metric đối xứng xác định dương $$g$$ của hình học Riemann bằng một 2-dạng vi phân đóng không suy biến $$\omega$$ trên không gian pha $$T^*M$$, ta thu được Hình học Symplectic — khung toán học tự nhiên của cơ học Hamilton, quang học hình học và thuật toán lấy mẫu HMC trong thống kê.
- **Hình học thông tin (*Information Geometry*):** Xem mỗi họ phân phối xác suất tham số $$p(x \mid \theta)$$ như một đa tạp Riemann trang bị **metric thông tin Fisher–Rao** (sinh từ phân kỳ Kullback–Leibler), từ đó khai sinh thuật toán *Natural Gradient Descent* bất biến với cách chọn tham số hóa của mạng nơ-ron.

### Liên thông trực tiếp trong hệ sinh thái khóa học
- **[Giải tích 1 và 2](https://nglelinh.github.io/calculus-self-learning/) & [Đại số tuyến tính](https://nglelinh.github.io/linear-algebra-self-learning/):** Toàn bộ Chương 14–15 của Giải tích 2 (tích phân mặt, thông lượng, công thức Stokes) tìm thấy ngôi nhà tự nhiên nhất trong ngôn ngữ dạng vi phân của Chương 05 khóa học này, còn hai dạng cơ bản ở Chương 03 chính là dạng song tuyến tính đối xứng và bài toán trị riêng.
- **[Tô-pô học](https://nglelinh.github.io/topology-self-learning/):** Cung cấp định nghĩa nền tảng về không gian Hausdorff, tính compact, phân loại mặt đóng hai chiều, đặc trưng Euler $$\chi(M)$$ và bó sợi (*fiber bundles*).
- **[Phương trình vi phân](https://nglelinh.github.io/differential-equation-self-learning/):** Phương trình đường trắc địa là hệ ODE phi tuyến cấp hai, trong khi mặt cực tiểu ($$H = 0$$), phương trình truyền nhiệt trên đa tạp và dòng Ricci là những bài toán PDE hình học trung tâm.
- **[Tối ưu hóa](https://nglelinh.github.io/optimization-for-data-science-self-learning/) & [Robotics](https://nglelinh.github.io/robotics-self-learning/):** Ứng dụng trực tiếp đạo hàm trắc địa và ánh xạ mũ $$\exp / \log$$ để tối ưu hóa dưới ràng buộc ma trận trực giao và điều khiển tư thế cánh tay/xe tự hành trên nhóm Lie $$SO(3), SE(3)$$.

---

*English Overview: **Differential Geometry Self-Learning** offers a clear, intuition-first yet mathematically precise **10-chapter course (37 Vietnamese core lessons plus 10 bilingual lessons on 2022–2026 research advances)**. Following the spirit of do Carmo, John M. Lee, and Tristan Needham, it progresses from Frenet frames, fundamental forms, and Gauss's Theorema Egregium to differential forms, covariant derivatives, Riemannian curvature, Lie groups, spacetime geometry, and modern applications in 3D graphics, robotics, and Geometric Deep Learning.*
