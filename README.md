# CB400 Revo 維修手冊助手

基於 Dify Chatflow 嘅雙路 RAG 助手，針對廣東話車房術語做 deterministic 映射，再分流查 Honda CB400 Revo Service Manual（英文）同 Impex 零件手冊（日文）。

## 目錄結構

```text
dify-cb400-revo/
├── README.md
├── .gitignore
├── dify/
│   └── CB400 Revo 維修手冊助手.yml   # 已 sanitize dataset_ids 同修正已知 typo
├── scripts/
│   ├── term_map.py                   # 由 Dify Code 節點抽出嘅術語映射邏輯（57 條）
│   └── test_term_map.py              # term_map 單元測試
├── docs/
│   ├── workflow.png                  # Dify Studio Chatflow 截圖
│   └── knowledge-base.png            # Dify Knowledge Base 截圖
└── examples/
    └── sample-queries.md             # 測試問題同術語替換例子
```

## 工作流程架構

```mermaid
flowchart LR
    Start[Start] --> Term[Code: Canto Term Map]
    Term --> TrEn[LLM: Translate EN]
    TrEn --> KB1[Knowledge: Service Manual]
    TrEn --> PartLLM[LLM: Identify Part / JA Query]
    PartLLM --> KB2[Knowledge: NC42 Impex JA]
    KB1 --> Gen[LLM: qwen3.8-flash]
    KB2 --> Gen
    Gen --> Ans[Answer]
```

### Studio Chatflow

![Dify Chatflow](docs/workflow.png)

### Knowledge Base（唔包含 PDF 原檔）

![Knowledge Base](docs/knowledge-base.png)

| 文件 | 語言 | 規模 | 檢索設定 |
| --- | --- | --- | --- |
| `cb400_revo_service_manual.pdf` | EN | ~748.8k words | Hybrid (`0.7` vector / `0.3` keyword), `top_k: 3`, rerank |
| `cb400_revo_nc42_impex_ja-ja.pdf` | JA | ~283.1k words | Hybrid (`0.7` vector / `0.3` keyword), `top_k: 3`, rerank |

> 因版權關係，呢個 repo **唔會提供** 上述 PDF 原檔。

## 技術亮點

- **Deterministic 術語前置映射**：用 Python regex 按 key 長度倒序（longest-match-first）將 57 條廣東話車房術語（例如 `盤頂淨口`、`偈油隔`、`火咀`、`磅尺`、`扑頭`）先轉成英文，避免 LLM 直接翻譯甩漏行話，減少向量檢索誤差。獨立抽出嘅版本見 [scripts/term_map.py](scripts/term_map.py)。
- **雙路檢索分流**：一條 branch 轉英文查 Service Manual（維修步驟／扭力規格），另一條 branch 轉日文／零件名稱查 Impex NC42 零件表。
- **本地化輸出約束**：最終回答節點嘅 system prompt 規定用香港繁體廣東話回答、保留正確字形（`扑頭`、`啦啦扑`、`磅尺`），並優先列出香港常用單位（`km`、`mm`、`km/h`、`lb ft`、`psi`）。
- **模型組合**（DSL `0.7.0`）：
  - Chat / Translation：`qwen3.8-flash`（`langgenius/tongyi` plugin `0.3.1`）
  - Embedding：`text-embedding-v4`（`openai_api_compatible`）
  - Rerank：`qwen3-rerank`（`langgenius/tongyi`）

## 匯入與部署步驟

1. **安裝 Dify Plugin**：喺 Dify Marketplace 安裝 `langgenius/tongyi`（`0.3.1`），並設定好 LLM、Embedding（`text-embedding-v4`）同 Rerank API。
2. **準備 Knowledge Base**：自行建立 Knowledge Base 並上傳兩份手冊 PDF，檔名建議維持 `cb400_revo_service_manual.pdf` 同 `cb400_revo_nc42_impex_ja-ja.pdf`（配合 `metadata_filtering_conditions`）。
3. **Import DSL**：匯入 [dify/CB400 Revo 維修手冊助手.yml](dify/CB400%20Revo%20維修手冊助手.yml)。
4. **重新綁定 Dataset**：YAML 入面嘅 `dataset_ids` 已 sanitize 做 `REPLACE_WITH_YOUR_DATASET_ID`，匯入後記得喺 `Knowledge Retrieval` 同 `Impex retrieval` 兩個節點重新選擇你自己嘅 Knowledge Base。

## 本機測試術語表

```bash
python3 -m unittest scripts/test_term_map.py -v
python3 scripts/term_map.py "換偈油同偈油隔，盤頂淨口要打幾多磅尺？"
```

## 已修正項目 & 已知限制（Caveats）

**已於本次整理修正（YAML + `scripts/term_map.py`）：**
- Sanitize 咗兩個檢索節點入面嘅 `dataset_ids`。
- 修正 `"油缸"": ": "fuel tank"` 嘅引號語法錯誤（改返做 `"油缸": "fuel tank"`）。
- 修正術語表英文串字：`oil fiter` → `oil filter`、`car burettor` → `carburetor`、`cylinder head casket` → `cylinder head gasket`。

**刻意保留／待確認（避免未測試就改動 Dify runtime 行為）：**
- 最終 `LLM` 節點雖然畫線接咗 `Impex retrieval`，但 `context` 目前只綁定咗 `Knowledge Retrieval`（`1711528915811.result`），匯入後如需同時將 Impex 零件結果塞入 prompt，記得把 `17875904416950.result` 加埋入 user prompt。
- `LLM (identify new parts number)` 目前引用 `1787295763508.reasoning_content`；如果更換為唔輸出 `reasoning_content` 嘅模型，建議改回引用 `text`。
- 兩個檢索節點採用 `retrieval_mode: multiple`，YAML 入面 `single_retrieval_config` 仲留有 Dify 匯出預設嘅 `gpt-3.5-turbo` 欄位（唔影響 multiple retrieval）。
