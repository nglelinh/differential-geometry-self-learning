window.EXPLORE_SCENES = {};
(function () {
  const K = window.ExploreKit;

  window.EXPLORE_SCENES["overview"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    K.initStage(svg);
    K.header(svg, L === "en" ? "Differential Geometry \u2014 Curves to Gauss\u2013Bonnet" : "H\u00ecnh h\u1ecdc vi ph\u00e2n \u2014 T\u1eeb \u0110\u01b0\u1eddng cong \u0111\u1ebfn Gauss\u2013Bonnet", L === "en" ? "Click each pillar (\u2197) to inspect moving frames, curvature, and geodesics" : "B\u1ea5m t\u1eebng tr\u1ee5 c\u1ed9t (\u2197) \u0111\u1ec3 kh\u00e1m ph\u00e1 khung \u0111\u1ed9ng, \u0111\u1ed9 cong v\u00e0 \u0111\u01b0\u1eddng tr\u1eafc \u0111\u1ecba");
    const c1 = K.card(svg, 42, 102, 274, 466, {
      accent: "#10b981",
      badge: L === "en" ? "PILLAR 1 \u00b7 CURVES" : "TR\u1ee4 C\u1ed8T 1 \u00b7 \u0110\u01af\u1edcNG CONG",
      title: L === "en" ? "Frenet\u2013Serret Frame" : "Khung Frenet\u2013Serret (T, N, B)",
      sub: "Curvature \u03ba \u00b7 Torsion \u03c4",
      formula: "T' = \u03baN,  B' = -\u03c4N",
      targetId: "frenet-curves", go: go
    });
    K.block(svg, "derivative-tangent", 66, 212, 104, 92, { label: "Tangent T", targetId: "frenet-curves", go: go });
    K.block(svg, "vector-field", 188, 212, 104, 92, { label: "Curvature \u03ba", targetId: "frenet-curves", go: go });
    K.block(svg, "eigen-transform", 94, 344, 170, 108, { label: "Triad TNB", targetId: "frenet-curves", go: go });
    K.mathPill(svg, 179, 498, 224, "Arc-length param s", { accent: "#10b981" });
    const c2 = K.card(svg, 343, 102, 274, 466, {
      accent: "#2563eb",
      badge: L === "en" ? "PILLAR 2 \u00b7 SURFACES" : "TR\u1ee4 C\u1ed8T 2 \u00b7 M\u1eb6T CONG",
      title: L === "en" ? "Gaussian & Mean Curvature" : "\u0110\u1ed9 cong Gauss & Trung b\u00ecnh",
      sub: "I, II Fundamental Forms",
      formula: "K = \u03ba\u2081 \u00b7 \u03ba\u2082,  H = (\u03ba\u2081 + \u03ba\u2082)/2",
      targetId: "surface-curvature", go: go
    });
    K.block(svg, "manifold-torus", 367, 212, 104, 92, { label: "Surface M", targetId: "surface-curvature", go: go });
    K.block(svg, "matrix-grid", 489, 212, 104, 92, { label: "1st / 2nd Form", targetId: "surface-curvature", go: go });
    K.block(svg, "optimization-valley", 395, 344, 170, 108, { label: "Saddle K<0", targetId: "surface-curvature", go: go });
    K.mathPill(svg, 480, 498, 224, "Theorema Egregium: K is intrinsic", { accent: "#2563eb" });
    const c3 = K.card(svg, 644, 102, 274, 466, {
      accent: "#7c3aed",
      badge: L === "en" ? "PILLAR 3 \u00b7 GLOBAL" : "TR\u1ee4 C\u1ed8T 3 \u00b7 TO\u00c0N C\u1ee4C",
      title: L === "en" ? "Geodesics & Gauss\u2013Bonnet" : "\u0110\u01b0\u1eddng tr\u1eafc \u0111\u1ecba & Gauss\u2013Bonnet",
      sub: "Shortest path \u00b7 \u03c7(M) = 2 - 2g",
      formula: "\u222c K dA = 2\u03c0 \u03c7(M)",
      targetId: "gauss-bonnet", go: go
    });
    K.block(svg, "manifold-torus", 668, 212, 104, 92, { label: "Euler \u03c7(M)", targetId: "gauss-bonnet", go: go });
    K.block(svg, "stokes-boundary", 790, 212, 104, 92, { label: "Boundary \u2202M", targetId: "gauss-bonnet", go: go });
    K.block(svg, "integral-riemann", 696, 344, 170, 108, { label: "Total \u222bK dA", targetId: "gauss-bonnet", go: go });
    K.mathPill(svg, 781, 498, 224, "Sphere: 4\u03c0 \u00b7 Torus: 0", { accent: "#7c3aed" });
    K.connector(svg, [[316, 330], [343, 330]], { arrow: true, flow: true, color: "#10b981" });
    K.connector(svg, [[617, 330], [644, 330]], { arrow: true, flow: true, color: "#2563eb" });
    const steps = [
      {
            "ch": "01",
            "title": {
                  "vi": "Khung Frenet",
                  "en": "Frenet Frame"
            },
            "desc": {
                  "vi": "Bộ ba trực chuẩn $(T,N,B)$ đo độ uốn $\\kappa$ và độ xoắn $\\tau$.",
                  "en": "Orthonormal triad $(T,N,B)$ measures curvature $\\kappa$ and torsion $\\tau$."
            }
      },
      {
            "ch": "02",
            "title": {
                  "vi": "Độ cong mặt",
                  "en": "Curvature"
            },
            "desc": {
                  "vi": "Phân loại điểm elip ($K>0$), yên ngựa ($K<0$) và trụ ($K=0$).",
                  "en": "Classifies elliptic ($K>0$), saddle ($K<0$), and parabolic ($K=0$) points."
            }
      },
      {
            "ch": "03",
            "title": {
                  "vi": "Gauss–Bonnet",
                  "en": "Gauss–Bonnet"
            },
            "desc": {
                  "vi": "Tổng độ cong toàn mặt chỉ phụ thuộc vào số lỗ (đặc trưng Euler).",
                  "en": "Total curvature depends purely on global Euler characteristic $\\chi(M)$."
            }
      }
];
    const groups = [c1, c2, c3];
    return K.stepController(ctx, steps, function (i) { K.highlightGroup(groups, i); });
  };

  window.EXPLORE_SCENES["frenet-curves"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    K.initStage(svg);
    K.header(svg, L === "en" ? "Frenet\u2013Serret Frame" : "Khung Frenet\u2013Serret (T, N, B)", L === "en" ? "Moving orthonormal triad along space curves" : "Chuy\u1ec3n \u0111\u1ed9ng c\u1ee7a khung tr\u1ef1c chu\u1ea9n d\u1ecdc theo \u0111\u01b0\u1eddng cong kh\u00f4ng gian");
    const s1 = K.card(svg, 48, 134, 248, 360, {
      accent: "#10b981",
      badge: "STEP 01",
      title: L === "en" ? "Tangent T" : "Ti\u1ebfp tuy\u1ebfn T",
      sub: "\u2016r'(s)\u2016 = 1",
      formula: "T = r'(s)"
    });
    K.block(svg, "derivative-tangent", 102, 256, 140, 118, { label: "Tangent" });
    K.mathPill(svg, 172, 428, 208, "Unit speed", { accent: "#10b981" });
    const s2 = K.card(svg, 356, 134, 248, 360, {
      accent: "#2563eb",
      badge: "STEP 02",
      title: L === "en" ? "Normal & \u03ba" : "Ph\u00e1p tuy\u1ebfn & \u03ba",
      sub: "T\u00e2m cong",
      formula: "\u03ba = \u2016T'(s)\u2016"
    });
    K.block(svg, "vector-field", 410, 256, 140, 118, { label: "Curvature" });
    K.mathPill(svg, 480, 428, 208, "Osculating circle", { accent: "#2563eb" });
    const s3 = K.card(svg, 664, 134, 248, 360, {
      accent: "#7c3aed",
      badge: "STEP 03",
      title: L === "en" ? "Torsion & B" : "Xo\u1eafn \u03c4 & B",
      sub: "R\u1eddi kh\u1ecfi m\u1eb7t ph\u1eb3ng",
      formula: "B = T \u00d7 N"
    });
    K.block(svg, "eigen-transform", 718, 256, 140, 118, { label: "Binormal" });
    K.mathPill(svg, 788, 428, 208, "3D twist", { accent: "#7c3aed" });
    K.connector(svg, [[296, 314], [356, 314]], { arrow: true, flow: true, color: "#10b981" });
    K.connector(svg, [[604, 314], [664, 314]], { arrow: true, flow: true, color: "#2563eb" });
    K.mathPill(svg, 480, 540, 560, "\u03ba and \u03c4 uniquely determine a curve up to rigid motion", { accent: "#10b981" });
    const steps = [
      {
            "ch": "01",
            "title": {
                  "vi": "Độ dài cung",
                  "en": "Arc length"
            },
            "desc": {
                  "vi": "Chuẩn hóa vận tốc bằng 1 để tách hình học khỏi tốc độ chạy.",
                  "en": "Unit speed decouples intrinsic shape from parameterization."
            }
      },
      {
            "ch": "01",
            "title": {
                  "vi": "Độ cong",
                  "en": "Curvature"
            },
            "desc": {
                  "vi": "Đo tốc độ quay của vector tiếp tuyến $T$ dọc cung.",
                  "en": "Measures how fast the tangent turns along the curve."
            }
      },
      {
            "ch": "01",
            "title": {
                  "vi": "Độ xoắn",
                  "en": "Torsion"
            },
            "desc": {
                  "vi": "Đo mức độ đường cong thoát khỏi mặt phẳng mật tiếp.",
                  "en": "Measures how rapidly the curve twists out of its osculating plane."
            }
      }
];
    const groups = [s1, s2, s3];
    return K.stepController(ctx, steps, function (i) { K.highlightGroup(groups, i); });
  };

  window.EXPLORE_SCENES["surface-curvature"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    K.initStage(svg);
    K.header(svg, L === "en" ? "Gaussian & Mean Curvature" : "\u0110\u1ed9 cong Gauss & Trung b\u00ecnh", L === "en" ? "First/second fundamental forms and local surface classification" : "D\u1ea1ng c\u01a1 b\u1ea3n I/II v\u00e0 ph\u00e2n lo\u1ea1i h\u00ecnh d\u1ea1ng c\u1ee5c b\u1ed9 c\u1ee7a m\u1eb7t cong");
    const s1 = K.card(svg, 48, 134, 248, 360, {
      accent: "#10b981",
      badge: "STEP 01",
      title: L === "en" ? "Metric I" : "Metric n\u1ed9i t\u1ea1i (I)",
      sub: "ds\u00b2 = Edu\u00b2+2Fdudv+Gdv\u00b2",
      formula: "Lengths & angles"
    });
    K.block(svg, "matrix-grid", 102, 256, 140, 118, { label: "Metric g_ij" });
    K.mathPill(svg, 172, 428, 208, "Intrinsic", { accent: "#10b981" });
    const s2 = K.card(svg, 356, 134, 248, 360, {
      accent: "#2563eb",
      badge: "STEP 02",
      title: L === "en" ? "Surface M" : "M\u1eb7t cong M",
      sub: "\u0110\u1ed9 cong ch\u00ednh \u03ba\u2081, \u03ba\u2082",
      formula: "K = \u03ba\u2081\u03ba\u2082"
    });
    K.block(svg, "manifold-torus", 410, 256, 140, 118, { label: "Torus / M" });
    K.mathPill(svg, 480, 428, 208, "K>0, K=0, K<0", { accent: "#2563eb" });
    const s3 = K.card(svg, 664, 134, 248, 360, {
      accent: "#7c3aed",
      badge: "STEP 03",
      title: L === "en" ? "Saddle / Minimal" : "Y\u00ean ng\u1ef1a & C\u1ef1c ti\u1ec3u",
      sub: "M\u00e0ng x\u00e0 ph\u00f2ng",
      formula: "H = 0, K \u2264 0"
    });
    K.block(svg, "optimization-valley", 718, 256, 140, 118, { label: "Saddle K<0" });
    K.mathPill(svg, 788, 428, 208, "Soap film", { accent: "#7c3aed" });
    K.connector(svg, [[296, 314], [356, 314]], { arrow: true, flow: true, color: "#10b981" });
    K.connector(svg, [[604, 314], [664, 314]], { arrow: true, flow: true, color: "#2563eb" });
    K.mathPill(svg, 480, 540, 560, "Sphere: K > 0 \u00b7 Cylinder: K = 0 \u00b7 Saddle: K < 0", { accent: "#2563eb" });
    const steps = [
      {
            "ch": "02",
            "title": {
                  "vi": "Metric",
                  "en": "Metric"
            },
            "desc": {
                  "vi": "Cho biết cách đo chiều dài cung và góc ngay trên mặt.",
                  "en": "Defines lengths and angles measured directly on the surface."
            }
      },
      {
            "ch": "02",
            "title": {
                  "vi": "Độ cong Gauss",
                  "en": "Gauss K"
            },
            "desc": {
                  "vi": "Tích hai độ cong chính — bất biến dưới phép đẳng cự.",
                  "en": "Product of principal curvatures — preserved by isometries."
            }
      },
      {
            "ch": "02",
            "title": {
                  "vi": "Mặt cực tiểu",
                  "en": "Minimal"
            },
            "desc": {
                  "vi": "Mặt xà phòng tự chọn diện tích nhỏ nhất với $H=0$.",
                  "en": "Soap films minimize area locally with zero mean curvature $H=0$."
            }
      }
];
    const groups = [s1, s2, s3];
    return K.stepController(ctx, steps, function (i) { K.highlightGroup(groups, i); });
  };

  window.EXPLORE_SCENES["gauss-bonnet"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    K.initStage(svg);
    K.header(svg, L === "en" ? "Geodesics & Gauss\u2013Bonnet" : "\u0110\u01b0\u1eddng tr\u1eafc \u0111\u1ecba & Gauss\u2013Bonnet", L === "en" ? "Bridging local differential geometry with global topology" : "C\u1ea7u n\u1ed1i gi\u1eefa h\u00ecnh h\u1ecdc vi ph\u00e2n c\u1ee5c b\u1ed9 v\u00e0 topo to\u00e0n c\u1ee5c");
    const s1 = K.card(svg, 48, 134, 248, 360, {
      accent: "#10b981",
      badge: "STEP 01",
      title: L === "en" ? "Geodesics" : "\u0110\u01b0\u1eddng tr\u1eafc \u0111\u1ecba",
      sub: "k_g = 0",
      formula: "Local shortest"
    });
    K.block(svg, "stokes-boundary", 102, 256, 140, 118, { label: "Geodesic" });
    K.mathPill(svg, 172, 428, 208, "Great circles", { accent: "#10b981" });
    const s2 = K.card(svg, 356, 134, 248, 360, {
      accent: "#2563eb",
      badge: "STEP 02",
      title: L === "en" ? "Total Curvature" : "T\u00edch ph\u00e2n K",
      sub: "Gom to\u00e0n m\u1eb7t",
      formula: "\u222c K dA"
    });
    K.block(svg, "integral-riemann", 410, 256, 140, 118, { label: "\u222b\u222b K dA" });
    K.mathPill(svg, 480, 428, 208, "Invariant sum", { accent: "#2563eb" });
    const s3 = K.card(svg, 664, 134, 248, 360, {
      accent: "#7c3aed",
      badge: "STEP 03",
      title: L === "en" ? "Euler \u03c7(M)" : "\u0110\u1eb7c tr\u01b0ng Euler",
      sub: "V - E + F = 2 - 2g",
      formula: "2\u03c0 \u03c7(M)"
    });
    K.block(svg, "manifold-torus", 718, 256, 140, 118, { label: "Topology" });
    K.mathPill(svg, 788, 428, 208, "Global invariant", { accent: "#7c3aed" });
    K.connector(svg, [[296, 314], [356, 314]], { arrow: true, flow: true, color: "#10b981" });
    K.connector(svg, [[604, 314], [664, 314]], { arrow: true, flow: true, color: "#2563eb" });
    K.mathPill(svg, 480, 540, 560, "On a sphere, triangle angles sum > \u03c0 (excess = \u222cK dA)", { accent: "#7c3aed" });
    const steps = [
      {
            "ch": "03",
            "title": {
                  "vi": "Trắc địa",
                  "en": "Geodesics"
            },
            "desc": {
                  "vi": "Máy bay bay theo cung tròn lớn để tối ưu quãng đường trên Trái Đất.",
                  "en": "Flights follow great-circle geodesics across the globe."
            }
      },
      {
            "ch": "03",
            "title": {
                  "vi": "Tích phân",
                  "en": "Total K"
            },
            "desc": {
                  "vi": "Phần cong dương bên ngoài mặt xuyến bù triệt để phần cong âm bên trong.",
                  "en": "Outer positive curvature on a torus cancels inner negative curvature."
            }
      },
      {
            "ch": "03",
            "title": {
                  "vi": "Topo",
                  "en": "Topology"
            },
            "desc": {
                  "vi": "Con số $2\\pi\\chi(M)$ khóa chặt hình học với số lỗ của bề mặt.",
                  "en": "Total curvature locks directly to the surface genus $g$."
            }
      }
];
    const groups = [s1, s2, s3];
    return K.stepController(ctx, steps, function (i) { K.highlightGroup(groups, i); });
  };

  window.CourseExplorer.init({
    storageKey: "dg-explore-lang",
    brand: { vi: "Kh\u00e1m ph\u00e1 H\u00ecnh h\u1ecdc vi ph\u00e2n", en: "Diff Geometry Explorer" },
    docTitle: { vi: "Kh\u00e1m ph\u00e1 H\u00ecnh h\u1ecdc vi ph\u00e2n \u2014 Interactive Explorer", en: "Differential Geometry Explorer \u2014 Interactive Concept Map" },
    rootId: "overview"
  });
})();
