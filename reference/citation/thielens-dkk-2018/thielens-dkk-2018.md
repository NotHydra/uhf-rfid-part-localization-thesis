# Reference: thielens-dkk-2018

## 1. Bibliographic Metadata

| Parameter | Source-Grounded Value |
|---|---|
| **Citation Key** | `thielens-dkk-2018` |
| **Source Title** | *A Comparative Study of On-Body Radio-Frequency Links in the 420 MHz–2.4 GHz Range* (PMC JATS XML `<article-title>`) |
| **Authors or Organization** | Arno Thielens, Robin Benarrouch, Stijn Wielandt, Matthew G. Anderson, Ali Moin, Andreia Cathelin, and Jan M. Rabaey (PMC JATS XML `<contrib-group>`) |
| **Publication** | *Sensors*, Volume 18, Issue 12, Article 4165, pp. 1–24 (PMC JATS XML `<article-meta>` and archived PDF) |
| **Publication Date** | 27 November 2018 (PMC JATS XML `<pub-date pub-type="epub">` and archived PDF, p. 1) |
| **PDF Length** | 24 pages |
| **Archival Format** | Gold Open Access PDF (`thielens-dkk-2018.pdf`) and official NCBI PMC JATS XML (`thielens-dkk-2018.xml`, `PMCID: PMC6308834`, `PMID: 30486453`) |
| **DOI or Identifier** | [10.3390/s18124165](https://doi.org/10.3390/s18124165), `PMCID: PMC6308834`, `PMID: 30486453` |
| **Access and License Statement** | Gold Open Access under the Creative Commons Attribution 4.0 International (CC BY 4.0) license (PMC JATS XML `<license>`) |

---

## 2. Standard Citation (Harvard Style)

> Thielens, A., Benarrouch, R., Wielandt, S., Anderson, M.G., Moin, A., Cathelin, A. dan Rabaey, J.M., 2018. A Comparative Study of On-Body Radio-Frequency Links in the 420 MHz–2.4 GHz Range. *Sensors*, 18(12), 4165, pp.1–24. https://doi.org/10.3390/s18124165.

### In-Text Citation & Locator Formatting Invariant
- **Narrative format**: `Thielens dkk. (2018, Sec. 2.1, 2.2.1, dan 2.2.3, pp. 4–5 dan 7)`
- **Parenthetical format**: `(Thielens dkk., 2018, Sec. 2.1, 2.2.1, dan 2.2.3, pp. 4–5 dan 7)`
- **Archival Evidence**: Archived Gold Open Access PDF (`thielens-dkk-2018.pdf`, 24 pages) and official NCBI PMC JATS XML (`thielens-dkk-2018.xml`, `PMCID: PMC6308834`), Section `2.1` ("Methodology and Scope", Equation 1, p. 4), Section `2.2.1` ("915 MHz Printed Folded Dipoles for UHF RFID", p. 5), and Section `2.2.3` ("Bluetooth Nodes at 2.4 GHz", p. 7).

---

## 3. Source-Supported Summary

- Received power measurements across wireless technologies are converted into relative powers in decibels ($P_{\mathrm{dB}}$) and fitted via a log-linear least-squares regression to two path loss models, beginning with the three-parameter log-distance path loss model $P_{\mathrm{dB}}(d) = P_0 - 10n \cdot \log_{10}(d/d_0) + \mathcal{N}(0, \sigma_p^2)$, where $P_0$ is the path loss at reference distance $d_0$, $d$ is the TX–RX separation distance, $n$ is the path loss exponent, and $\mathcal{N}(0, \sigma_p^2)$ represents zero-mean lognormal variance with standard deviation $\sigma_p$ (`Sec. 2.1`, p. 4, Equation 1).
- In the `915 MHz` UHF RFID printed folded-dipole measurements, 50 two-port S-parameter measurements ($S_{21}$ and $S_{12}$) are executed at each separation position and pooled into `100` $S_{12/21}$ samples used as the input for fitting the path loss models in Equations (1) and (2) (`Sec. 2.2.1`, p. 5).
- In the active wireless transceiver measurements registering RSSI values in dBm over time as a proxy for received power, `100` samples are retained per TX–RX separation distance and fed into Equations (1) and (2) in order to fit the path loss models (`Sec. 2.2.3`, p. 7).
