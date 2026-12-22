---
meta:
  id: "tool:relion.class2d@v5.0.1"
  name: "RELION 5.0.1 2D 分类（VDAM/EM）"
  description: "对提取后的单颗粒堆栈执行二维无参考分类与噪声清洗，输出按类平均图与粒子归属表。"
  owner: "team:demo_structbio"
  created_at: "2026-12-20T10:00:00+08:00"
  access: "L2-V"
  sanitized: true
  state: "active"
  supersedes: null
  derived_from: []
spec:
  domain: "cryoem"
  inputs:
    - { name: "particles_star", contract: "cryoem.particle_stack@v1", required: true, description: "提取后的单颗粒 STAR 堆栈" }
  outputs:
    - { name: "classified_star", contract: "cryoem.class2d_result@v1", description: "2D 分类粒子归属表与类平均图" }
  params:
    mask_diameter_A: { type: "number", default: 200, unit: "A", description: "圆形掩模直径；过大引入邻近串扰，过小截断边缘" }
    nr_classes: { type: "integer", default: 50, description: "2D 类别数" }
    use_vdam: { type: "boolean", default: true, description: "启用 VDAM 梯度算法" }
    nr_mpi: { type: "integer", default: 1, description: "MPI 进程数；启用 VDAM 时必须固定为 1" }
  error_domain:
    - { condition: "use_vdam == true && nr_mpi > 1", severity: "hard_block", description: "VDAM 模式不支持多 MPI 进程" }
impl:
  storage_or_protocol: "cli_package"
  uri: "relion_refine --grad"
  deployment:
    runtime: "Linux / CUDA 12.x / RELION 5.0.1"
    hardware_req: "1x GPU (>= 24 GB VRAM), >= 64 GB RAM"
    description: "单卡 GPU 即可高效运行"
---

## 使用说明
高密度颗粒视野出现邻近重影时，建议按 20 A 步长收缩 `mask_diameter_A`。
