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
| `dg_0201_space_curves_helix_knots.py` | `SpaceCurvesHelixKnots` | `dg-0201-space-curves-helix-knots` | Đường cong trong không gian (chương 2) |
| `dg_0202_surfaces_tangent_normal.py` | `SurfacesTangentNormal` | `dg-0202-surfaces-tangent-normal` | Bề mặt & bản đồ (chương 2) |
| `dg_0203_implicit_surfaces_gaussian_splatting.py` | `ImplicitSurfacesGaussianSplatting` | `dg-0203-implicit-surfaces-gaussian-splatting` | Bề mặt ẩn & Gaussian Splatting (chương 2) |

Dựng: mỗi phần một `--media_dir` riêng để các lần dựng song song không đụng nhau, ví dụ
`manim -qh --frame_rate 30 --disable_caching --media_dir ~/tmp/dg13/hq_p1 covariant_derivative_polar.py Part1`,
rồi `MEDIA=~/tmp/dg13 ./make_covariant_derivative_polar.sh` (crf 24).
