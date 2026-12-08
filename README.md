# fab-risk-radar

On December 8 the question for substrate buyers is which additions can fill an order by March 7. Ibiden's November board approval covers JPY 171.5 billion at Ono, with mass production planned from FY2030. I would ask for an allocation on an existing line before using that investment to cover a delivery this winter. [Ibiden board notice](https://www.ibiden.com/ir/items/261130_koteshisan.pdf)

The evidence gives a different answer at ASE. Lujhu phase one opened on November 13. Phase two broke ground that day. A buyer can now ask which packages have qualified in phase one and what volume the supplier will commit. The announcement gives no customer-specific units. [ASE announcement](https://ase.aseglobal.com/ch/press-room/lujhu-plant-phase-1-inauguration-and-phase-2-groundbreaking/)

## December screen

| Node | June 30 | December 8 | What to check |
|---|---:|---:|---|
| Ibiden, Gifu cluster | 0.58 | 0.58, high | Separate existing allocations, Gama's FY2027 plan and the later Ono expansions. |
| Unimicron, Taoyuan | 0.55 | 0.55, high | Group substrate revenue rose 26% from Q2. Confirm the order's plant and qualified product. |
| ASE, Kaohsiung | 0.51 | 0.50, watch | Distinguish operating phase one from construction of phase two. |

The rubric adds fixed weights for node type, tier and evidence category. ASE's 0.01 move comes from the evidence mix. It does not measure a change in failure frequency. The December 8 screen covers 90 days through March 7, 2027. The June screen remains available for its original window. [December evidence and report](reports/2026-12-substrate-osat.md) · [June archive](reports/2026-06-substrate-osat.md)

## Try it

```powershell
python frr.py show
python frr.py show --month 2026-06 --evaluated-on 2026-10-19
python frr.py score --slice substrate-osat --month 2026-12
python frr.py validate
```

The CLI reads committed data offline. The December evidence CSV pins its review date so rebuilding it after month-end preserves the original horizon.

## Live demo

An interactive web view of the same ranked screen `python frr.py show` prints, reading
the committed `data/scores/` + `data/evidence/` artifacts directly.

local:

```
pip install -r requirements.txt
streamlit run streamlit_app.py
```

deploy: Streamlit Community Cloud -> New app -> repo `AthenaTheOwl/fab-risk-radar`,
branch `main`, main file `streamlit_app.py`.

<!-- live URL: https://<app>.streamlit.app -->

## How it connects

The node set under all of these is one graph; fab-risk-radar scores the risk on it.

- [chip-supply-chain-map](https://github.com/AthenaTheOwl/chip-supply-chain-map) — the
  underlying graph this repo consumes as an export.
- [wafer-to-watt](https://github.com/AthenaTheOwl/wafer-to-watt) — cross-references
  accelerator commitments against the same nodes.
- [multitier-psi](https://github.com/AthenaTheOwl/multitier-psi) — runs sealed
  cross-OEM intersection queries over the same graph schema.

## Layout

```
fab-risk-radar/
  AGENTS.md
  LICENSE
  README.md
  specs/
    0001-foundation/
      requirements.md
      design.md
      tasks.md
      acceptance.md
  docs/
    first-pr.md
    forecast-applicability.md
  src/
    frr/                # cli, graph, evidence, scoring, report, validation
  data/
    chip_graph_export.json   # from chip-supply-chain-map
  reports/              # checked-in markdown report per screen
  decisions/            # DEC-FRR-* architectural choices
```

## Method update

[October method update: An elapsed forecast window becomes history](docs/forecast-applicability.md).

## License

MIT. See [LICENSE](LICENSE).
