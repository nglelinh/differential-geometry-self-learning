# Reel Manim cho khoá Hình học vi phân (1080x1920, 30 fps, nền navy)

Nguồn của các mục `### Video ngắn` trong bài học. Video nằm ở `public/videos/reels/<slug>.mp4`, nhúng bằng
`{% include reel.html src="<slug>.mp4" caption="..." %}`.
Chỉ dựng trên máy của Linh (môi trường `~/teaching/.venv-manim`, Manim CE 0.22). Không có LaTeX: mọi chữ dùng
`Text` / `MarkupText` (chỉ số bằng `<sup>`/`<sub>`), không dùng `MathTex`. Trên macOS: Georgia cho tiêu đề, Arial cho chữ.

- `common.py`: cấu hình khung 9x16 đơn vị (lấy từ khoá Đại số tuyến tính).
- `fx_glow.py`: bút phát sáng, vệt sao chổi, chớp sáng.
- `dg_theme.py`: bố cục cố định (tiêu đề, chú thích, hình, bảng công thức), lưới cực, mũi tên rẻ, `redraw()` thay cho
  `always_redraw`, ghi mốc nhịp vào `_parts/` (không commit). `DRAFT=1` dựng nháp 540x960.
- Bản đầu im lặng; lời dẫn và mốc giây trong `vo_scripts_<tên>.py`.

| scene file | class | slug | bài |
|---|---|---|---|
| `covariant_derivative_polar.py` | `Part1` … `Part8` (ghép bằng `make_covariant_derivative_polar.sh`) | `covariant-derivative-polar` | 12 (chương 6) |
| `dg_0301_first_fundamental_form.py` | `FirstFundamentalForm` | `dg-0301-first-fundamental-form` | 6 (chương 3) |
| `dg_0302_second_fundamental_form.py` | `SecondFundamentalForm` | `dg-0302-second-fundamental-form` | 7 (chương 3) |
| `dg_0303_discrete_curvature_jacobian.py` | `DiscreteCurvatureJacobian` | `dg-0303-discrete-curvature-jacobian` | tùy chọn (chương 3) |

Dựng: mỗi phần một `--media_dir` riêng để các lần dựng song song không đụng nhau, ví dụ
`manim -qh --frame_rate 30 --disable_caching --media_dir ~/tmp/dg13/hq_p1 covariant_derivative_polar.py Part1`,
rồi `MEDIA=~/tmp/dg13 ./make_covariant_derivative_polar.sh` (crf 24).
