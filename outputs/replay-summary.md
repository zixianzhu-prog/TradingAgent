# 历史时间回放汇总

> 不使用事后信息补写检出日期。没有历史语料的案例明确标为缺数据，不计入命中率。

## 已运行案例

| 案例 | 状态 | 检出日 | 市场反应日 | 30日超额 | 90日超额 | 180日超额 | 365日超额 | 判断 |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | --- |
| covid-2020 | completed | 2020-01-26 | 未取得可靠日期 | +33.1% | +63.3% | +144.3% | +318.5% | hit |
| ebola-2014 | silent | — | 未取得可靠日期 | — | — | — | — | missed-detection |
| mpox-2022 | silent | — | 未取得可靠日期 | — | — | — | — | missed-detection |
| zika-2016 | silent | — | 未取得可靠日期 | — | — | — | — | missed-detection |

## 已定义但缺历史数据的案例

### mrna-vaccines-2020（趋势）

- 窗口：2020-03-01 至 2020-12-31；期望主题：mRNA vaccine
- 缺少：PubMed, bioRxiv/medRxiv, dated news or GDELT, SEC filings
- 处理：在补齐带发布日期的语料以前，不生成检测日、候选公司或收益。

### glp1-obesity-2021-2023（趋势）

- 窗口：2021-01-01 至 2023-12-31；期望主题：GLP-1 obesity
- 缺少：PubMed, ClinicalTrials.gov history, dated news or GDELT, SEC filings
- 处理：在补齐带发布日期的语料以前，不生成检测日、候选公司或收益。

### ai-drug-discovery-2018-2021（趋势）

- 窗口：2018-01-01 至 2021-12-31；期望主题：AI drug discovery
- 缺少：PubMed, bioRxiv, dated news or GDELT, SEC filings
- 处理：在补齐带发布日期的语料以前，不生成检测日、候选公司或收益。

### covid-therapeutics-hype-2020（假警报）

- 窗口：2020-02-01 至 2020-12-31；期望主题：COVID therapeutic
- 缺少：dated news or GDELT, ClinicalTrials.gov history, SEC filings
- 处理：在补齐带发布日期的语料以前，不生成检测日、候选公司或收益。

### telehealth-hype-2021（假警报）

- 窗口：2020-07-01 至 2021-12-31；期望主题：telehealth
- 缺少：dated news or GDELT, company filings, historical prices
- 处理：在补齐带发布日期的语料以前，不生成检测日、候选公司或收益。

## 数据源建议

- 科研趋势：PubMed E-utilities、bioRxiv/medRxiv 历史 API。
- 新闻热度与假警报：GDELT 历史新闻、WHO/CDC 历史公告；必须保存原始发布日期。
- 公司映射：SEC 当时可见的 S-1、10-K、10-Q、8-K；不得使用后来提交的文件。
- 市场反应：拆分前复权历史 OHLCV，并保留退市股票以控制幸存者偏差。
