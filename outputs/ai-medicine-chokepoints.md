# AI 医疗上游瓶颈图

截至 2026-12-23。卡位理论：不买显而易见的受益者，买受益者必须依赖的环节。

> 方法：在医疗行业运营公司近 15 个月的 SEC 文件中，检索“供应商名称 + sole supplier / single source”同时出现的文件。SEC 检索没有邻近搜索，两个词可能出现在不同段落，所以这是线索而不是确证；每个例子都附文件链接以便核对。“依赖措辞占比”= 提到该供应商的全部文件中，同时带有唯一供应商措辞的比例；无处不在的合作方或竞争对手占比低，真正的瓶颈占比应偏高。

| 环节 | 供应商 | 美股代码 | 披露依赖的医疗公司 | 其中 AI 医疗公司 | 依赖措辞占比 | 例子 |
| --- | --- | --- | ---: | ---: | ---: | --- |
| Imaging hardware | GE HealthCare | GEHC | 36 | 9 | 36% | [ALGN](https://www.sec.gov/Archives/edgar/data/1097149/000109714926000014/algn-20251231.htm), [BRKR](https://www.sec.gov/Archives/edgar/data/1109354/000119312526082523/brkr-20251231.htm), [EXAS](https://www.sec.gov/Archives/edgar/data/1124140/000112414026000011/exas-20251231.htm), [HOLX](https://www.sec.gov/Archives/edgar/data/859737/000085973725000072/holx-20250927.htm), [IRTC](https://www.sec.gov/Archives/edgar/data/1388658/000138865826000094/irtc-20260930.htm) |
| Sequencing instruments | Illumina | ILMN | 31 | 9 | 48% | [GRAL](https://www.sec.gov/Archives/edgar/data/1699031/000162828026017319/gral-20251231.htm), [EXAS](https://www.sec.gov/Archives/edgar/data/1124140/000112414026000011/exas-20251231.htm), [NAUT](https://www.sec.gov/Archives/edgar/data/1808805/000180880526000052/naut-20260930.htm), [ADPT](https://www.sec.gov/Archives/edgar/data/1478320/000119312526076902/adpt-20251231.htm), [CAI](https://www.sec.gov/Archives/edgar/data/2019410/000201941026000016/cai-20251231.htm) |
| Lab instruments & reagents | Thermo Fisher | TMO | 67 | 7 | 51% | [BTAI](https://www.sec.gov/Archives/edgar/data/1720893/000110465926095965/btai-20260630x10q.htm), [AGPU](https://www.sec.gov/Archives/edgar/data/1446159/000117184326002094/poai20251231_10k.htm), [BRKR](https://www.sec.gov/Archives/edgar/data/1109354/000119312526082523/brkr-20251231.htm), [NAUT](https://www.sec.gov/Archives/edgar/data/1808805/000180880526000052/naut-20260930.htm), [CAI](https://www.sec.gov/Archives/edgar/data/2019410/000201941025000028/cai-20250930.htm) |
| Compute & cloud | Google Cloud | GOOGL | 33 | 4 | 26% | [VBIX](https://www.sec.gov/Archives/edgar/data/797542/000149315226013205/form10-k.htm), [RXRX](https://www.sec.gov/Archives/edgar/data/1601830/000160183026000039/rxrx-20251231.htm), [SOPH](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm), [TEM](https://www.sec.gov/Archives/edgar/data/1717115/000119312526066961/tem-20251231.htm), [WEAV](https://www.sec.gov/Archives/edgar/data/1609151/000160915126000074/weav-20260630.htm) |
| Imaging hardware | Siemens Healthineers | 无美股/未上市 | 19 | 4 | 59% | [GEHC](https://www.sec.gov/Archives/edgar/data/1932393/000193239326000007/gehc-20251231.htm), [HOLX](https://www.sec.gov/Archives/edgar/data/859737/000085973725000072/holx-20250927.htm), [NNOX](https://www.sec.gov/Archives/edgar/data/1795251/000121390026050191/ea0282652-20f_nanox.htm), [OM](https://www.sec.gov/Archives/edgar/data/1484612/000119312526051278/om-20251231.htm), [ARAY](https://www.sec.gov/Archives/edgar/data/1138723/000143774926035560/aray20260930_10q.htm) |
| Lab instruments & reagents | QIAGEN | QGEN | 13 | 2 | 50% | [GENB](https://www.sec.gov/Archives/edgar/data/2100782/000119312526083190/generate_bio_424b4.htm), [SOPH](https://www.sec.gov/Archives/edgar/data/1840706/000184070626000006/soph-20251231.htm), [FMS](https://www.sec.gov/Archives/edgar/data/1333141/000110465926019005/fms-20251231x20f.htm), [PACB](https://www.sec.gov/Archives/edgar/data/1299130/000129913026000138/pacb-20260930.htm), [QDEL](https://www.sec.gov/Archives/edgar/data/1906324/000190632426000008/qdel-20251228.htm) |
| Clinical data & EHR | Epic Systems | 无美股/未上市 | 7 | 2 | 52% | [EXAS](https://www.sec.gov/Archives/edgar/data/1124140/000112414026000011/exas-20251231.htm), [AIAI](https://www.sec.gov/Archives/edgar/data/2096362/000149315226047623/forms-1.htm), [HLYK](https://www.sec.gov/Archives/edgar/data/1680139/000121390026062879/ea0292204-s1a2_health.htm), [HSIC](https://www.sec.gov/Archives/edgar/data/1000228/000100022826000013/hsic-20251227.htm), [SNSE](https://www.sec.gov/Archives/edgar/data/1829802/000119312526132014/snse-20251231.htm) |
| Contract manufacturing | Lonza | 无美股/未上市 | 41 | 1 | 55% | [GENB](https://www.sec.gov/Archives/edgar/data/2100782/000119312526083190/generate_bio_424b4.htm), [CABA](https://www.sec.gov/Archives/edgar/data/1759138/000175913826000047/caba-20260930.htm), [JAZZ](https://www.sec.gov/Archives/edgar/data/1232524/000123252426000013/jazz-20251231.htm), [LQDA](https://www.sec.gov/Archives/edgar/data/1819576/000110465926124752/lqda-20260930x10q.htm), [MXCT](https://www.sec.gov/Archives/edgar/data/1287098/000110465926034557/mxct-20251231x10k.htm) |
| Sequencing instruments | Pacific Biosciences | PACB | 5 | 0 | 33% | [EIKN](https://www.sec.gov/Archives/edgar/data/1861123/000119312526130395/eikn_form_10-k_2025.htm), [GH](https://www.sec.gov/Archives/edgar/data/1576280/000157628026000013/gh-20251231.htm), [PSNL](https://www.sec.gov/Archives/edgar/data/1527753/000119312526076615/psnl-20251231.htm), [BNGO](https://www.sec.gov/Archives/edgar/data/1411690/000141169026000007/bngo-20251231.htm), [PCSC](https://www.sec.gov/Archives/edgar/data/2017526/000114036126025588/ny20061080x17_424b4.htm) |
| Sequencing instruments | Oxford Nanopore | 无美股/未上市 | 0 | 0 | — |  |
| Sequencing instruments | Element Biosciences | 无美股/未上市 | 0 | 0 | — |  |
| Lab instruments & reagents | Roche | 无美股/未上市 | 0 | 0 | — |  |
| Lab instruments & reagents | Agilent | A | 0 | 0 | — |  |
| Lab instruments & reagents | Bio-Rad | BIO | 0 | 0 | — |  |
| Imaging hardware | Philips | PHG | 0 | 0 | — |  |
| Compute & cloud | NVIDIA | NVDA | 0 | 0 | — |  |
| Compute & cloud | Amazon Web Services | AMZN | 0 | 0 | — |  |
| Compute & cloud | Microsoft Azure | MSFT | 0 | 0 | — |  |
| Clinical data & EHR | Oracle Health | ORCL | 0 | 0 | 18% |  |
| Contract manufacturing | Samsung Biologics | 无美股/未上市 | 0 | 0 | — |  |
| Contract manufacturing | WuXi | 无美股/未上市 | 0 | 0 | — |  |

## 非公司类瓶颈

- **FDA clearance**：1,709 AI-enabled device authorizations on FDA's list; Radiology accounts for 76%.
- **Reimbursement (CMS CPT / NTAP codes)**：Payment codes decide whether an AI product earns revenue. Tracked for reviewed companies from their filings (e.g. HeartFlow CPT 75580, Ceribell NTAP, Natera ADLT); a systematic CMS feed is not added yet.
