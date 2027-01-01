window.EXPLORE_CHAPTERS = {
  "01": {
    "vi": "Đường cong & Khung Frenet",
    "en": "Curves & Frenet Frame"
  },
  "02": {
    "vi": "Mặt cong & Độ cong Gauss",
    "en": "Surfaces & Curvature"
  },
  "03": {
    "vi": "Đường trắc địa & Gauss–Bonnet",
    "en": "Geodesics & Gauss–Bonnet"
  }
};

window.EXPLORE_NODES = {
  "overview": {
    "id": "overview",
    "level": 1,
    "parent": null,
    "scene": "overview",
    "children": [
      "frenet-curves",
      "surface-curvature",
      "gauss-bonnet"
    ],
    "rel": [],
    "chapters": [
      "01",
      "02",
      "03"
    ],
    "title": {
      "vi": "Bản đồ Hình học vi phân",
      "en": "Differential Geometry Map"
    },
    "lead": {
      "vi": "Từ khung Frenet–Serret trên đường cong đến dạng cơ bản, độ cong Gauss nội tại và định lý Gauss–Bonnet.",
      "en": "From Frenet–Serret frames on curves to Gaussian curvature and the Gauss–Bonnet theorem."
    },
    "what": {
      "vi": "Hình học vi phân dùng giải tích trên đa tạp cong để phân biệt tính chất nội tại với cách nhúng vào không gian 3D.",
      "en": "Differential geometry applies calculus to curved surfaces, separating intrinsic from extrinsic geometry."
    },
    "how": {
      "vi": "Định lý Gauss–Bonnet nối độ cong hình học với đặc trưng Euler topo: $$\\iint_M K\\, dA + \\int_{\\partial M} k_g\\, ds = 2\\pi \\chi(M)$$",
      "en": "Gauss–Bonnet links local curvature to global topology: $$\\iint_M K\\, dA + \\int_{\\partial M} k_g\\, ds = 2\\pi \\chi(M)$$"
    },
    "why": {
      "vi": "Ngôn ngữ trực tiếp của Thuyết tương đối rộng, đồ họa 3D, thị giác máy tính và robot học.",
      "en": "Native language of general relativity, 3D geometry processing, and robotics."
    },
    "specs": [
      [
        {
          "vi": "Đường cong",
          "en": "Curves"
        },
        "Độ cong $\\kappa$, độ xoắn $\\tau$, khung $(T, N, B)$"
      ],
      [
        {
          "vi": "Độ cong mặt",
          "en": "Surface K"
        },
        "Gauss $K = \\kappa_1\\kappa_2$, Mean $H = \\frac{\\kappa_1+\\kappa_2}{2}$"
      ]
    ],
    "fact": {
      "vi": "Định lý Tuyệt diệu (Theorema Egregium) của Gauss khẳng định $K$ là bất biến nội tại — uốn cong không co giãn không đổi $K$.",
      "en": "Gauss's Theorema Egregium proves $K$ is intrinsic — bending without stretching preserves $K$."
    }
  },
  "frenet-curves": {
    "id": "frenet-curves",
    "level": 2,
    "parent": "overview",
    "scene": "frenet-curves",
    "children": [],
    "rel": [
      "surface-curvature",
      "gauss-bonnet"
    ],
    "chapters": [
      "01"
    ],
    "title": {
      "vi": "Khung Frenet–Serret (T, N, B)",
      "en": "Frenet–Serret Frame"
    },
    "lead": {
      "vi": "Hai hàm vô hướng độ cong $\\kappa(s)$ và độ xoắn $\\tau(s)$ xác định duy nhất một đường cong 3D.",
      "en": "Curvature $\\kappa(s)$ and torsion $\\tau(s)$ uniquely determine a 3D curve up to rigid motion."
    },
    "what": {
      "vi": "Tham số hóa theo độ dài cung $s$ khiến vector tiếp tuyến $T(s)$ luôn có độ dài 1.",
      "en": "Arc-length parameterization keeps the tangent vector $T(s)$ unit-length."
    },
    "how": {
      "vi": "Hệ phương trình Frenet–Serret: $$T' = \\kappa N,\\quad N' = -\\kappa T + \\tau B,\\quad B' = -\\tau N$$",
      "en": "Frenet–Serret equations: $$T' = \\kappa N,\\quad N' = -\\kappa T + \\tau B,\\quad B' = -\\tau N$$"
    },
    "why": {
      "vi": "Ứng dụng trực tiếp thiết kế đường ray, quỹ đạo camera và cánh tay robot.",
      "en": "Used in rail design, camera paths, and robotic trajectories."
    },
    "specs": [
      [
        {
          "vi": "Đường tròn $R$",
          "en": "Circle $R$"
        },
        "$\\kappa = 1/R,\\ \\tau = 0$"
      ],
      [
        {
          "vi": "Đường phẳng",
          "en": "Planar curve"
        },
        "$\\tau \\equiv 0$"
      ]
    ],
    "fact": {
      "vi": "Ma trận chuyển động Frenet là ma trận phản đối xứng — bảo toàn trực chuẩn mọi lúc.",
      "en": "The Frenet matrix is skew-symmetric, preserving frame orthonormality everywhere."
    }
  },
  "surface-curvature": {
    "id": "surface-curvature",
    "level": 2,
    "parent": "overview",
    "scene": "surface-curvature",
    "children": [],
    "rel": [
      "frenet-curves",
      "gauss-bonnet"
    ],
    "chapters": [
      "02"
    ],
    "title": {
      "vi": "Độ cong Gauss & Trung bình",
      "en": "Gaussian & Mean Curvature"
    },
    "lead": {
      "vi": "Mặt trụ có vẻ cong nhưng $K=0$ nên trải phẳng được thành giấy; mặt cầu $K>0$ thì KHÔNG.",
      "en": "A cylinder rolls flat ($K=0$); a sphere ($K>0$) never maps flat without distortion."
    },
    "what": {
      "vi": "Dạng cơ bản I đo khoảng cách/góc nội tại; dạng II đo độ uốn theo pháp tuyến để tính $\\kappa_1, \\kappa_2$.",
      "en": "First form measures intrinsic metric; second form measures normal bending for $\\kappa_1, \\kappa_2$."
    },
    "how": {
      "vi": "Độ cong Gauss tính từ tỷ số định thức: $$K = \\frac{LN - M^2}{EG - F^2}$$",
      "en": "Gaussian curvature formula: $$K = \\frac{LN - M^2}{EG - F^2}$$"
    },
    "why": {
      "vi": "Giải thích vì sao mọi bản đồ thế giới đều bị méo và giúp phân đoạn lưới 3D.",
      "en": "Explains unavoidable map distortion and drives 3D mesh segmentation."
    },
    "specs": [
      [
        {
          "vi": "Mặt cầu bán kính R",
          "en": "Sphere R"
        },
        "$K = +1/R^2$"
      ],
      [
        {
          "vi": "Mặt cực tiểu",
          "en": "Minimal"
        },
        "$H = 0$ (màng xà phòng)"
      ]
    ],
    "fact": {
      "vi": "Đó là lý do ăn miếng pizza gập chữ U theo chiều ngang làm nó không bị gãy rủ xuống ($K=0$).",
      "en": "Folding a pizza slice lengthwise keeps it stiff because $K=0$ forbids bending both ways."
    }
  },
  "gauss-bonnet": {
    "id": "gauss-bonnet",
    "level": 2,
    "parent": "overview",
    "scene": "gauss-bonnet",
    "children": [],
    "rel": [
      "frenet-curves",
      "surface-curvature"
    ],
    "chapters": [
      "03"
    ],
    "title": {
      "vi": "Đường trắc địa & Gauss–Bonnet",
      "en": "Geodesics & Gauss–Bonnet"
    },
    "lead": {
      "vi": "Dù bạn làm móp mặt cầu hay mặt xuyến thế nào, tổng độ cong Gauss $\\iint K\\,dA$ vẫn không đổi!",
      "en": "No matter how you dent a sphere or torus, its total Gaussian curvature never changes!"
    },
    "what": {
      "vi": "Đường trắc địa là đường thẳng tổng quát trên mặt cong (vòng tròn lớn trên quả địa cầu).",
      "en": "Geodesics generalize straight lines on curved surfaces (great circles on Earth)."
    },
    "how": {
      "vi": "Với mặt đóng định hướng có $g$ lỗ: $$\\iint_M K\\, dA = 2\\pi (2 - 2g)$$",
      "en": "For a closed orientable surface of genus $g$: $$\\iint_M K\\, dA = 2\\pi (2 - 2g)$$"
    },
    "why": {
      "vi": "Một trong những định lý đẹp nhất toán học, mở đường cho đa tạp Riemann và Chern–Gauss–Bonnet.",
      "en": "One of mathematics' crown jewels, generalizing to Riemannian geometry."
    },
    "specs": [
      [
        {
          "vi": "Mặt cầu ($g=0$)",
          "en": "Sphere ($g=0$)"
        },
        "$\\chi = 2 \\implies \\iint K\\,dA = 4\\pi$"
      ],
      [
        {
          "vi": "Mặt xuyến ($g=1$)",
          "en": "Torus ($g=1$)"
        },
        "$\\chi = 0 \\implies \\iint K\\,dA = 0$"
      ]
    ],
    "fact": {
      "vi": "Tổng ba góc tam giác trắc địa trên mặt cầu luôn lớn hơn $180^\\circ$ đúng bằng phần diện tích $\\iint K\\,dA$.",
      "en": "Spherical triangle angle excess equals the exact enclosed curvature $\\iint K\\,dA$."
    }
  }
};
