---
layout: default
title: Trang chủ
lang: vi
---

<div style="text-align: center; padding: 3em 0 2em 0;">
    <h1 style="font-size: 2.5em; margin-bottom: 0.5em; color: #268bd2;">Tự học Hình học Vi phân</h1>
    <p style="font-size: 1.3em; color: #666; max-width: 800px; margin: 0 auto;">
        Hành trình từ Đường cong phẳng đến Độ cong của Vũ trụ
    </p>
</div>

<div style="max-width: 900px; margin: 0 auto; padding: 0 1em;">
{% include mezon-community.html %}
</div>

<div class="dg-home" style="max-width: 900px; margin: 0 auto; padding: 2em 1em;" markdown="1">

## Giới thiệu khóa học

**Hình học vi phân** dùng giải tích để nghiên cứu đường cong, mặt cong và không gian cong. Đây là ngôn ngữ của **thuyết tương đối rộng**, và là công cụ quen thuộc trong **vật lý lý thuyết**, **đồ họa máy tính**, **robot** và **học máy**.

Khóa học đi từ những đối tượng đơn giản nhất (đường cong, mặt cong) đến tensor độ cong Riemann, nhóm Lie và không-thời gian. Mỗi bài theo một nguyên tắc:

> **Trực giác trước, công thức sau. Hình học trước, đại số sau.**

---

## Cấu trúc khóa học

Khóa học gồm **10 chương** (Chương 00 đến Chương 09) với **hơn 20 bài giảng**.

Mỗi chương còn có một **bài tùy chọn** về các tiến bộ gần đây (khoảng 2022–2026): học sâu hình học, tối ưu trên đa tạp, robot, thị giác máy tính và tính toán số trong thuyết tương đối. Các bài này không thay thế lý thuyết, chỉ cho thấy kiến thức được dùng ở đâu. Chúng có bản tiếng Việt và tiếng Anh.

### Chương 00: Nền tảng
*Công cụ toán học cần có trước khi bắt đầu*

Trước khi nghiên cứu không gian cong, bạn cần nắm vững ngôn ngữ của không gian phẳng:

- **Đại số tuyến tính:** vectơ, covector, tensor, không gian đối ngẫu
- **Giải tích nhiều biến:** đạo hàm riêng, ma trận Jacobi, định lý hàm ngược
- **Tô-pô:** tập mở, liên tục, đa tạp, bản đồ (chart)
- **Phương trình vi phân:** trường vectơ, dòng (flow)

[Bắt đầu Chương 00 →]({{ site.baseurl }}/contents/vi/chapter00/)

### Chương 01: Hình học như nghiên cứu về biến đổi trơn
*Từ Euclid đến Riemann*

Hành trình bắt đầu với đối tượng đơn giản nhất: **đường cong trong không gian**.

- Tham số hóa đường cong
- Độ dài cung và tham số hóa lại
- Độ cong và hệ Frenet (tiếp tuyến, pháp tuyến, trùng pháp tuyến)
- Độ xoắn: đo mức "vặn" của đường cong trong không gian ba chiều

**Ý chính:** hình dạng của một đường cong được xác định hoàn toàn bởi hai hàm số: độ cong $$\kappa(s)$$ và độ xoắn $$\tau(s)$$.

[Vào Chương 01 →]({{ site.baseurl }}/contents/vi/chapter01/)

### Chương 02: Từ đường cong đến mặt cong
*Bước vào thế giới hai chiều*

- Mặt chính quy
- Mặt phẳng tiếp xúc
- Vectơ pháp tuyến
- Ví dụ kinh điển: mặt cầu, mặt xuyến, mặt yên ngựa

**Câu hỏi trung tâm:** làm sao mô tả một mặt cong mà không cần nhìn nó từ bên ngoài?

[Vào Chương 02 →]({{ site.baseurl }}/contents/vi/chapter02/)

### Chương 03: Đo độ cong
*Hai dạng cơ bản*

Đây là phần cốt lõi của hình học mặt cong cổ điển.

- **Dạng cơ bản thứ nhất:** metric, dùng để đo độ dài, góc và diện tích
- **Dạng cơ bản thứ hai:** đo mức uốn của mặt trong không gian bao quanh
- **Độ cong Gauss** $$K$$ và **độ cong trung bình** $$H$$
- Phân loại điểm: elliptic ($$K > 0$$), parabolic ($$K = 0$$), hyperbolic ($$K < 0$$)

**Kết quả quan trọng:** độ cong Gauss $$K$$ không đổi khi ta uốn mặt mà không kéo giãn.

[Vào Chương 03 →]({{ site.baseurl }}/contents/vi/chapter03/)

### Chương 04: Hình học nội tại
*Theorema Egregium của Gauss*

Từ đây ta không cần nhìn mặt cong từ bên ngoài nữa.

- **Theorema Egregium:** độ cong Gauss tính được chỉ bằng các phép đo trên mặt
- **Đường trắc địa:** đường "thẳng nhất" trên mặt cong
- Phương trình đường trắc địa
- Vận chuyển song song

**Ý nghĩa:** một con kiến sống trên mặt cong vẫn phát hiện được độ cong mà không cần nhìn từ trên cao.

[Vào Chương 04 →]({{ site.baseurl }}/contents/vi/chapter04/)

### Chương 05: Dạng vi phân
*Công cụ để tích phân trên đa tạp*

- **Dạng vi phân:** 1-dạng, 2-dạng, k-dạng
- **Tích ngoài (tích nêm)** của các dạng vi phân
- **Đạo hàm ngoài:** toán tử $$d$$
- **Định lý Stokes tổng quát:** $$\int_{\partial \Omega} \omega = \int_{\Omega} d\omega$$

**Ý chính:** một công thức duy nhất thay cho các định lý Green, Gauss và Stokes cổ điển.

[Vào Chương 05 →]({{ site.baseurl }}/contents/vi/chapter05/)

### Chương 06: Tensor và liên kết
*Ngôn ngữ của vật lý hiện đại*

- **Tensor:** đối tượng hình học không phụ thuộc hệ tọa độ
- **Trường tensor:** gán một tensor cho mỗi điểm
- **Liên kết affine:** cách nối các không gian tiếp xúc với nhau
- **Đạo hàm hiệp biến:** đạo hàm trên đa tạp cong

**Câu hỏi:** làm sao so sánh hai vectơ đặt ở hai điểm khác nhau trên một mặt cong? Câu trả lời là cần một liên kết.

[Vào Chương 06 →]({{ site.baseurl }}/contents/vi/chapter06/)

### Chương 07: Hình học Riemann
*Phần trung tâm của khóa học*

Chương này gom lại mọi thứ đã học.

- **Đa tạp Riemann:** không gian cong có metric
- **Tensor độ cong Riemann:** đo độ cong của không gian n chiều
- **Tensor Ricci** và **độ cong vô hướng**
- Phương trình đường trắc địa và độ lệch trắc địa

**Ứng dụng:** đây là phần toán học nằm sau **thuyết tương đối rộng** của Einstein.

[Vào Chương 07 →]({{ site.baseurl }}/contents/vi/chapter07/)

### Chương 08: Nhóm Lie và vật lý
*Khi hình học gặp đại số*

Nhóm Lie là đa tạp có cấu trúc nhóm, dùng để mô tả các phép đối xứng liên tục.

- **Nhóm Lie:** SO(3), SU(2), nhóm Lorentz
- **Đại số Lie:** không gian tiếp xúc tại phần tử đơn vị
- **Ánh xạ mũ:** đi từ đại số Lie lên nhóm Lie
- **Định lý Noether:** đối xứng dẫn đến định luật bảo toàn
- **Không-thời gian trong thuyết tương đối:** metric Minkowski, nón ánh sáng

[Vào Chương 08 →]({{ site.baseurl }}/contents/vi/chapter08/)

### Chương 09: Chủ đề nâng cao và ứng dụng
*Hình học vi phân trong đời sống*

- **Định lý pizza:** vì sao gập miếng pizza thì nó không rủ xuống?
- **Đường bay quốc tế:** vì sao máy bay bay theo cung tròn lớn?
- **Bong bóng xà phòng:** mặt có diện tích nhỏ nhất
- **Lỗ đen và thuyết tương đối:** hình học của không-thời gian cong
- **Định lý quả bóng lông:** vì sao trên Trái Đất luôn có một điểm lặng gió?
- **Hình học hyperbolic và tranh của Escher**

[Vào Chương 09 →]({{ site.baseurl }}/contents/vi/chapter09/)

---

## Khóa học dành cho ai

- **Sinh viên toán, vật lý** muốn hiểu hình học hiện đại
- **Kỹ sư, lập trình viên** làm đồ họa 3D, robot hoặc học máy
- **Người tự học** muốn hiểu thuyết tương đối
- **Người làm nghiên cứu** cần công cụ hình học cho lĩnh vực của mình

**Cần biết trước:** giải tích nhiều biến, đại số tuyến tính cơ bản, quen đọc ký hiệu toán học.

## Cách học

Mỗi bài giảng đi theo thứ tự:

1. **Trực giác và ví dụ thực tế:** bắt đầu bằng hình ảnh cụ thể
2. **Định nghĩa chính xác**
3. **Ví dụ tính toán** để làm quen với công thức
4. **Định lý quan trọng**
5. **Ứng dụng** trong vật lý, kỹ thuật và đời sống
6. **Bài tập** để củng cố

> **Lưu ý:** hình học vi phân không dễ. Nhưng nếu kiên nhẫn đi từng bước, bạn sẽ có một cách nhìn mới về không gian.

---

## Tài liệu tham khảo

- **do Carmo, M.**, *Differential Geometry of Curves and Surfaces* (giáo trình chính)
- **Lee, J. M.**, *Introduction to Smooth Manifolds* (tiếp cận hiện đại)
- **Spivak, M.**, *A Comprehensive Introduction to Differential Geometry* (5 tập, chi tiết nhất)
- **O'Neill, B.**, *Elementary Differential Geometry* (dễ tiếp cận)
- **Kobayashi & Nomizu**, *Foundations of Differential Geometry* (nâng cao)

## Tác giả và liên hệ

Khóa học do **Nguyễn Lê Linh** biên soạn. Có câu hỏi hoặc góp ý về nội dung, bạn vào [clan Mezon của các khóa học toán](https://mezon.ai/invite/2129788545399787520) hoặc gửi email tới [nglelinh@gmail.com](mailto:nglelinh@gmail.com).

---

## Bắt đầu ngay

<div style="text-align: center; margin: 3em 0;">
<a href="{{ site.baseurl }}/contents/vi/chapter00/" style="display: inline-block; padding: 1em 2em; background-color: #268bd2; color: white; text-decoration: none; border-radius: 5px; font-size: 1.2em; font-weight: bold;">Bắt đầu từ Chương 00 →</a>
</div>

<div style="text-align: center; color: #888; font-style: italic; margin-top: 2em;">
"Hình học là nghệ thuật suy luận đúng từ những hình vẽ sai." <br>
— George Pólya
</div>

</div>
