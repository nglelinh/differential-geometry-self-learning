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
| `dg_0001_linear_algebra_flat_space.py` | `LinearAlgebraFlatSpace` | `dg-0001-linear-algebra-flat-space` | 0.1 (chương 0) |
| `dg_0001b_covectors_dual_space.py` | `CovectorsDualSpace` | `dg-0001b-covectors-dual-space` | 0.1b (chương 0) |
| `dg_0002_multivariable_calculus_jacobian.py` | `MultivariableCalculusJacobian` | `dg-0002-multivariable-calculus-jacobian` | 0.2 (chương 0) |
| `dg_0003_topology_manifolds.py` | `TopologyManifolds` | `dg-0003-topology-manifolds` | 0.3 (chương 0) |
| `dg_0004_ode_flows_manifolds.py` | `OdeFlowsManifolds` | `dg-0004-ode-flows-manifolds` | 0.4 (chương 0) |
| `dg_0101_geometry_as_smooth_change.py` | `GeometryAsSmoothChange` | `dg-0101-geometry-as-smooth-change` | 1.1 (chương 1) |
| `dg_0102_smooth_curves_parametrization.py` | `SmoothCurvesParametrization` | `dg-0102-smooth-curves-parametrization` | 1.2 (chương 1) |
| `dg_0103_curvature_frenet_frame.py` | `CurvatureFrenetFrame` | `dg-0103-curvature-frenet-frame` | 1.3 (chương 1) |
| `dg_0104_curves_curvature_constraints.py` | `CurvesCurvatureConstraints` | `dg-0104-curves-curvature-constraints` | 1.4 tùy chọn (chương 1) |
| `dg_0201_space_curves_helix_knots.py` | `SpaceCurvesHelixKnots` | `dg-0201-space-curves-helix-knots` | Đường cong trong không gian (chương 2) |
| `dg_0202_surfaces_tangent_normal.py` | `SurfacesTangentNormal` | `dg-0202-surfaces-tangent-normal` | Bề mặt & bản đồ (chương 2) |
| `dg_0203_implicit_surfaces_gaussian_splatting.py` | `ImplicitSurfacesGaussianSplatting` | `dg-0203-implicit-surfaces-gaussian-splatting` | Bề mặt ẩn & Gaussian Splatting (chương 2) |
| `dg_0301_first_fundamental_form.py` | `FirstFundamentalForm` | `dg-0301-first-fundamental-form` | 6 (chương 3) |
| `dg_0302_second_fundamental_form.py` | `SecondFundamentalForm` | `dg-0302-second-fundamental-form` | 7 (chương 3) |
| `dg_0303_discrete_curvature_jacobian.py` | `DiscreteCurvatureJacobian` | `dg-0303-discrete-curvature-jacobian` | tùy chọn (chương 3) |
| `dg_0401_theorema_egregium.py` | `TheoremaEgregiumReel` | `dg-0401-theorema-egregium` | 8 (chương 4) |
| `dg_0402_geodesics.py` | `GeodesicsReel` | `dg-0402-geodesics` | 9 (chương 4) |
| `dg_0403_graph_ricci_flow.py` | `GraphRicciFlowReel` | `dg-0403-graph-ricci-flow` | Tùy chọn (chương 4) |

Dựng: mỗi phần một `--media_dir` riêng để các lần dựng song song không đụng nhau, ví dụ
`manim -qh --frame_rate 30 --disable_caching --media_dir ~/tmp/dg13/hq_p1 covariant_derivative_polar.py Part1`,
rồi `MEDIA=~/tmp/dg13 ./make_covariant_derivative_polar.sh` (crf 24).

- `sat_math_kit.py`: bộ giao diện Satellite Math 9:16 (1080x1920, 24 fps, không LaTeX).
- `dub_vieneu_48k.py`: lồng tiếng offline VieNeu (`v3turbo`, Hải Đăng, 48000 Hz) + nhạc nền nhẹ.
