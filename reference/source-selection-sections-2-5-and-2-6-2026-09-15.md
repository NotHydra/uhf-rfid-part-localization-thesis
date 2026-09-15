# Source Selection for Proposal Sections 2.5 and 2.6

## Scope and Selection Criteria

This record documents the literature selected on 15 September 2026 to repair the theoretical and evaluation basis of Proposal Sections 2.5 and 2.6. A source was accepted only when it was published from 2018 through 2026, legally available in full from the publisher, identifiable through a DOI, and able to support a specific claim or equation through an exact page locator. The selection also excluded literature whose central method would introduce machine learning into the undergraduate thesis scope.

## Accepted Sources

| Citation | Access Evidence | Exact Evidence Used | Manuscript Role |
|---|---|---|---|
| Iannizzotto et al. (2022) | Publisher-hosted *Sensors* PDF, DOI [10.3390/s22093523](https://doi.org/10.3390/s22093523), Creative Commons Attribution 4.0 | Equation 5 and its parameter definitions on p. 10 | Alpha-trimmed mean formulation, symmetric tail removal, and ceiling-based integer sample count |
| Jo and Kim (2018) | Publisher-hosted *Sensors* PDF, DOI [10.3390/s18113987](https://doi.org/10.3390/s18113987), Creative Commons Attribution 4.0 | Equations 8 through 11 on p. 5 | Circle subtraction, elimination of quadratic terms, two-dimensional matrix construction, and direct full-rank solution |
| Schyga et al. (2022) | Publisher-hosted *Sensors* PDF, DOI [10.3390/s22072797](https://doi.org/10.3390/s22072797), Creative Commons Attribution 4.0 | System-level black-box operation on p. 11 and error reporting with repeated-experiment comparison on pp. 19-20 | System-level black-box testing, time-aligned evaluation, position-error summaries, and the basis for assessing repeatability across repeated experiments |
| Pereira (2025) | Publisher-hosted *Sensors* PDF, DOI [10.3390/s25082542](https://doi.org/10.3390/s25082542), Creative Commons Attribution 4.0 | LDPL model, distance inversion, and circle equations on p. 14, with Euclidean positioning error on p. 18 | Passive UHF RFID LDPL formulation, algebraically correct inversion, trilateration circles, and two-dimensional Euclidean error |

## Retained Supporting Sources

Tong et al. (2018, p. 5) remains limited to overlapping time-window segmentation. Zhang et al. (2021, pp. 6-7) remains limited to two-way passive UHF RFID propagation and multipath effects. Cannizzaro et al. (2020, p. 6) remains the source of the adapted three-circle illustration, but no longer receives attribution for the general LLS matrix equation. Stefanoni et al. (2025, pp. 27-28) remains the source for nonlinear geometric range consistency. Jiang et al. (2020, pp. 4-6) remains limited to DFSA behavior and does not receive attribution for the researcher-defined inventory-completeness equation.

## Rejected Candidate

Huang and Guo (2024) was rejected because its central positioning method depends on machine learning. Incorporating it would expand the undergraduate thesis beyond the approved deterministic UHF RFID, truncated-mean, LDPL, and LLS scope.

## Resulting Methodological Corrections

- Equation (2.1) now defines the integer trimming count explicitly with a ceiling operation. The provisional minimum is seven raw samples so at least three samples remain for every permitted sample count, while insufficient sets are rejected instead of receiving an unsupported arithmetic-mean fallback.
- Equations (2.2) and (2.3) now use an algebraically consistent LDPL sign convention and per-antenna calibration parameters.
- The calibrated quantity is defined as an empirical horizontal-distance mapping for the tested elevation configuration, avoiding an unsupported equivalence between three-dimensional radio path length and two-dimensional circle radius.
- Equation (2.5) now states the geometry matrix and right-hand-side vector explicitly. Its algebraic residual is not used as a geometric consistency test for the square full-rank system.
- Out-of-bounds coordinates are retained as scientific evidence and rejected from operational updates instead of being clamped to the area boundary.
- MAE and RMSE are treated as position-accuracy error metrics. Precision is assessed separately through dispersion across repeated estimates at fixed reference positions.
- The 100 percent black-box pass requirement is limited to the defined traceable test suite and is not interpreted as proof of exhaustive failure freedom.
- The inventory-completeness equation and the 2-3 second, 30 second, and 120 second settings are identified as researcher-defined provisional parameters requiring empirical evaluation.

## Stored Evidence

Each accepted source is preserved as a paired archival PDF and formal technical English Markdown representation under its dedicated `reference/citation/` directory. No source from the quarantined `reference/temp/`, `reference/itk-students/`, or `reference/other-students/` directories was consulted.
