# AIS 帧岸台实验室（52-aisframe）

所属领域：**系统与存储** · 子方向：畸形字节流对抗编解码。  
行业场景：海事 **AIS VDM** 岸台 — 六比特装甲、比特场抽取、VDM 分片拼装。

## 功能概览

- **armoring**：NMEA 校验 + six-bit 装甲还原  
- **vdm**：多片 AIVDM 拼装；分片序号跳变（如 1→3 丢中间片）**禁拼装**，绝不假完成  
- **fields**：比特场读取与常见消息类型解码  
- **timeline**：UTC 时隙册与航迹草稿/正式分层；跳号断片只入拼装草稿廊  
- **bitregistry**：**比特场登记表**驱动的十五个畸形切口（0x5202 分片序号跳变已接线）  

### 跳号断片口径（aisframe-02）

海事岸台必须先拍板一种口径，落库后不得改口（页面：VDM 摄入 → 跳号断片口径）：

| 口径 | 落账结局 |
| --- | --- |
| 甲 `batch_reject` | 批次内检出跳号断层，整批分片连坐作废，正式航迹册零增，同批单帧不放行 |
| 乙 `quarantine_draft` | 跳号分片剥入拼装草稿廊留证计数，同批序号连续的合规多片照常升正式册，双账不串扰 |

- 拼装状态灯只对真齐套示绿；跳号草稿永不点成完成齐套。
- 内存当班上限：未齐套桶 / 总分片 / 单桶分片 / 分片总数 / 桶存活时长均有硬上限，
  高频跳号碎片风暴下装配缓冲不越界（`/api/memory/guard`）。
- 口径与上限可用环境变量设定：`AISFRAME_FRAG_SKIP_POLICY`、`AISFRAME_FRAG_MAX_BUCKETS` 等。
- 复现样本：`fixtures/ais_frg_02_gap.txt`（AIS-FRG-02，3 片流丢了第 2 片）。

## 技术栈

- 后端：Python FastAPI + SQLite（`AISFRAME_DB`，默认 `data/aisframe.sqlite`）  
- 前端：Vue 3 静态页（`static/`）  
- 交付：`Dockerfile` + `docker-compose.yml`，服务端口 **15441**  

## 一键起栈（Docker）

```bash
docker compose up -d --build
```

浏览器访问：`http://localhost:15441/`  
默认账号：**ais01** / **ais01**

## 本地开发

```bash
python -m venv .venv
.venv\Scripts\pip install -r requirements.txt
set AISFRAME_DB=data/aisframe.sqlite
set AISFRAME_FIXTURES=fixtures
set PYTHONPATH=backend
.venv\Scripts\uvicorn aisframe.app:app --reload --port 15441
```

## 跳号断片验收接口

| 接口 | 作用 |
| --- | --- |
| `GET/POST /api/policy/frag-skip` | 口径拍板（一经落库拒绝改口） |
| `GET /api/assembly/lamp` | 拼装状态灯 + 三面收口明细 |
| `GET /api/assembly/drafts` | 跳号草稿廊留证、批次定案、内存高水位 |
| `GET /api/memory/guard` | 拼装缓冲当班上限与高水位 |
| `GET /api/timeline/summary` | 正式/草稿点数与拼装灯 |

## 测试与行数

```bash
set PYTHONPATH=backend
pytest -q
python scripts/count_loc.py
```

夹具：`fixtures/vdm_samples.txt`（全合规样例）、`fixtures/ais_frg_02_gap.txt`（跳号断片样本）、
`fixtures/seed.json`（冷启动时隙与航迹）。

## 与姊妹母仓差异

| 仓 | 登记机制 | 场景 |
| --- | --- | --- |
| 50-walseg | 页型表 | WAL 段文件 |
| 51-mllpbench | 段型目录 | HL7 MLLP |
| **52-aisframe** | **比特场登记表** | AIS VDM |