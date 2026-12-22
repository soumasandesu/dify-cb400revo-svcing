# 測試問題與術語替換例子

以下展示輸入經過 [scripts/term_map.py](../scripts/term_map.py) 之後嘅 deterministic 替換結果（唔包含 LLM 最終生成答案，因為實際回覆取決於你匯入嘅 PDF 索引結果）。

| 廣東話輸入 | `term_map` 輸出 (`processed_query`) | 預期檢索方向 |
| --- | --- | --- |
| `換偈油同偈油隔，盤頂淨口要打幾多磅尺？` | `換 engine oil 同 oil filter ， cylinder head gasket 要打幾多 torque wrench ？` | Service Manual（扭力／程序） |
| `CB400 Revo 攝嘩佬間隙係幾多 mm？` | `CB400 Revo  valve clearance adjustment 間隙係幾多 mm？` | Service Manual（規格） |
| `拆油缸要用幾大扑頭同啦啦扑？` | `拆 fuel tank 要用幾大 socket 同 ratchet wrench ？` | Service Manual（工具／拆裝） |
| `火咀同蓋佬嘅零件號係乜？` | ` spark plug 同 ignition coil 嘅零件號係乜？` | Impex JA 零件手冊（建議確認已將 Impex 結果接入最終 LLM prompt） |
| `部車水滾，係唔係水膽或者水泵問題？` | `部車 over heat ，係唔係 thermostat 或者 water pump 問題？` | Service Manual（排障） + Impex JA |

> 提示：自己部署完 Dify 之後，可以將 1–2 張真實問答截圖或錄影 GIF 補入 `docs/`，展示效果會更直觀。
