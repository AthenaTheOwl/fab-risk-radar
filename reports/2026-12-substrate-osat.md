# FabRiskRADAR substrate-osat report - 2026-12

Ranked 90-day disruption view for ABF substrate and advanced-packaging OSAT nodes.
Evidence cutoff 2026-12-08. Each node has at least three public evidence items.

## ranked nodes

### 1. Ibiden Ogaki ABF substrate cluster (Japan)

- rubric score: 0.580
- band: high
- node kind: abf-substrate
- evidence:
  - filing: On November 30 Ibiden approved about JPY 171.5 billion of planned investment at Ono. The company schedules mass production from FY2030, outside this screen. (https://www.ibiden.com/ir/items/261130_koteshisan.pdf)
  - filing: The 2026 integrated report schedules sequential operation at Gama Cell 6 from FY2027 for AI ASIC substrates. The Gifu cluster has multiple expansion dates. (https://www.ibiden.com/ir/items/IntegratedReport2026_en.pdf#page=28)
  - news: On October 21 NVIDIA described its reservation advance at Ono. It expected additional capacity to begin ramping in Q1 2028. The counterparty gave no current-quarter shipment quantity. (https://nvidianews.nvidia.com/news/nvidia-and-supply-chain-partners-expand-capacity-to-accelerate-ai-infrastructure-buildout)

### 2. Unimicron Taoyuan substrate cluster (Taiwan)

- rubric score: 0.550
- band: high
- node kind: abf-substrate
- evidence:
  - filing: Unimicron reported Q3 group substrate sales up 26% on Q2 and 69% year over year in its October earnings deck. Neither figure measures Taoyuan output. (https://cdn.financialreports.eu/financialreports/media/filings/52270/2026/RNS/52270_rns_2026-11-11_827a3b3f-2f2d-4502-b1fa-6d3ea0dbf30d.pdf)
  - news: On October 21 NVIDIA described the reservation at Unimicron’s KF site and a projected Q2 2027 start for added capacity. That message contains no Taoyuan allocation. (https://nvidianews.nvidia.com/news/nvidia-and-supply-chain-partners-expand-capacity-to-accelerate-ai-infrastructure-buildout)
  - manual: On September 8 at 05:00, Unimicron finance director Victor Hsu distinguished the existing Yangmei plant from Yangmei Plant 2, which he scheduled for 2028. He identified long-term agreements across several plants without giving a near-term site allocation. (https://www.alphamemo.ai/en/free-transcripts/16441190-6e69-482a-afc1-c342364940eb)

### 3. ASE Kaohsiung advanced packaging (Taiwan)

- rubric score: 0.500
- band: watch
- node kind: advanced-packaging-osat
- evidence:
  - news: On November 13 ASE inaugurated the first Lujhu phase in Kaohsiung and broke ground on the second. Only the first had entered operations. Neither statement quantifies qualified customer output. (https://ase.aseglobal.com/ch/press-room/lujhu-plant-phase-1-inauguration-and-phase-2-groundbreaking/)
  - filing: ASE’s October 29 Q3 results show group assembly, testing and materials revenue at NT$150.6 billion versus NT$125.1 billion in Q2. The group total does not isolate Lujhu. (https://www.sec.gov/Archives/edgar/data/1122411/000095010326016323/dp255782_6k.htm)
  - news: ASE and WUS announced a Kaohsiung advanced-packaging collaboration on May 8. The agreement describes a separate expansion program and gives no count of December customer packages. (https://ase.aseglobal.com/press-room/ase-and-wus-announce-strategic-expansion/)

## methodology

The v0.1 rubric combines node type, tier, and evidence-source mix. It is a deterministic screening score, not a forecast model. Each score is a sum of fixed weights capped at 0.85, so it ranks nodes but is not a calibrated probability; no calibration backtest exists yet.

- schema: `schemas/disruption-score.schema.json`
- evidence schema: `schemas/evidence-item.schema.json`
- decision: `decisions/DEC-FRR-001-evidence-rubric.md`
