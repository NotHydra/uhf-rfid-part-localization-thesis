# Reference: zhang-dkk-2022

## 1. Bibliographic Metadata

| Parameter | Source-Grounded Value |
|---|---|
| **Citation Key** | `zhang-dkk-2022` |
| **Source Title** | *A Review of Radio Frequency Identification Sensing Systems for Structural Health Monitoring* (PMC JATS XML `<article-title>`) |
| **Authors or Organization** | Muchao Zhang, Zhaoting Liu, Chuan Shen, Jianbo Wu, and Aobo Zhao (PMC JATS XML `<contrib-group>`) |
| **Publication** | *Materials*, Volume 15, Issue 21, Article 7851, pp. 1–28 (PMC JATS XML `<article-meta>` and archived PDF) |
| **Publication Date** | 7 November 2022 (PMC JATS XML `<pub-date pub-type="epub">`) |
| **PDF Length** | 28 pages |
| **DOI or Identifier** | [10.3390/ma15217851](https://doi.org/10.3390/ma15217851), `PMCID: PMC9656519` |
| **Access and License Statement** | Gold Open Access under the Creative Commons Attribution 4.0 International (CC BY 4.0) license (PMC JATS XML `<license>`) |

---

## 2. Standard Citation (Harvard Style)

> Zhang, M., Liu, Z., Shen, C., Wu, J. dan Zhao, A., 2022. A Review of Radio Frequency Identification Sensing Systems for Structural Health Monitoring. *Materials*, 15(21), 7851, pp.1–28. https://doi.org/10.3390/ma15217851.

---

## 3. Source-Supported Summary

- The Friis backscatter formulation models received tag backscatter power as decaying inversely with the fourth power of distance ($d^{-4}$) according to Equation (5), $P_r(\varepsilon_{\mathrm{eff}}) = P_t \left(\frac{G_R G_T(\varepsilon_{\mathrm{eff}}) \lambda^2}{(4\pi d)^2}\right)^2 \cdot \tau(\varepsilon_{\mathrm{eff}})$, where $P_t$ is reader transmitted power, $G_R$ and $G_T(\varepsilon_{\mathrm{eff}})$ are reader and tag antenna gains, $\lambda$ is carrier wavelength, $d$ is reading distance, and $\tau(\varepsilon_{\mathrm{eff}})$ is the chip-to-antenna impedance-matching transmission coefficient (`Sec. 4.1.1`, p. 6, Equation 5).
- Commercial RFID readers report received backscatter power on a logarithmic scale as RSSI according to Equation (6), $\mathrm{RSSI} = 10 \log_{10}(P_r(\varepsilon_{\mathrm{eff}}))$, where $P_r(\varepsilon_{\mathrm{eff}})$ is expressed in milliwatts ($\text{mW}$) and RSSI is expressed in decibels relative to one milliwatt ($\text{dBm}$) (`Sec. 4.1.1`, p. 6, Equation 6).
- When a standard passive UHF RFID tag is placed close to or directly on a metallic surface, metal boundary conditions reduce antenna gain and degrade impedance matching and radiation patterns (`Sec. 5.1.1`).
- By image theory, a nearby metallic surface acts as a ground plane producing an opposing image current ($I_{\mathrm{image}} = -I_{\mathrm{tag}}$) such that received backscatter power vanishes ($P_r(\Delta z) = 0$) as effective separation $\Delta z \to 0$, requiring dielectric separation or an anti-metal patch/ground-plane topology (`Sec. 5.1.1`, Equation 13, Figure 14).
