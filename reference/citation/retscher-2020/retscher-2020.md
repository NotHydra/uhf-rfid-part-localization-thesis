# Reference: retscher-2020

## 1. Bibliographic Metadata

| Parameter | Source-Grounded Value |
|---|---|
| **Citation Key** | `retscher-2020` |
| **Source Title** | *Fundamental Concepts and Evolution of Wi-Fi User Localization: An Overview Based on Different Case Studies* (PMC JATS XML `<article-title>`) |
| **Authors or Organization** | Guenther Retscher (PMC JATS XML `<contrib-group>`) |
| **Publication** | *Sensors*, Volume 20, Issue 18, Article 5121, pp. 1–36 (PMC JATS XML `<article-meta>` and archived PDF) |
| **Publication Date** | 8 September 2020 (PMC JATS XML `<pub-date pub-type="epub">` and archived PDF, p. 1) |
| **PDF Length** | 36 pages |
| **Archival Format** | Gold Open Access PDF (`retscher-2020.pdf`) and official NCBI PMC JATS XML (`retscher-2020.xml`, `PMCID: PMC7570930`) |
| **DOI or Identifier** | [10.3390/s20185121](https://doi.org/10.3390/s20185121), `PMCID: PMC7570930` |
| **Access and License Statement** | Gold Open Access under the Creative Commons Attribution 4.0 International (CC BY 4.0) license (PMC JATS XML `<license>`) |

---

## 2. Standard Citation (Harvard Style)

> Retscher, G., 2020. Fundamental Concepts and Evolution of Wi-Fi User Localization: An Overview Based on Different Case Studies. *Sensors*, 20(18), 5121, pp.1–36. https://doi.org/10.3390/s20185121.

---

## 3. Source-Supported Summary

- Signal power is expressed in the logarithmic unit decibel-milliwatt ($\text{dBm}$) referenced to $1\text{ mW}$, where $1\text{ mW}$ equals $0\text{ dBm}$, powers above $1\text{ mW}$ produce positive $\text{dBm}$ values, and powers below $1\text{ mW}$ produce negative $\text{dBm}$ values according to Equation (1): $P_{\text{dBm}} = 10 \cdot \log_{10}\!\left(\frac{P_{\text{mW}}}{1\text{ mW}}\right)$ (`Sec. 2.1`, p. 4, Equation 1).
- As electromagnetic waves propagate away from a transmitter, signal attenuation reduces received power so measured RSS values typically fall into negative $\text{dBm}$ levels (`Sec. 2.1`, p. 4).
- Free-space signal attenuation is described by the one-way Friis free-space path loss formulation $\text{FSPL}_{\text{dB}} = 10 \cdot \log_{10}\!\left(\left(\frac{4\pi d f}{c}\right)^2\right)$, showing received power decaying with the inverse square of distance ($d^{-2}$) under ideal one-way line-of-sight propagation (`Sec. 2.2.1`, p. 5, Equation 2).
- In empirical indoor log-distance path loss models, free-space propagation corresponds to a path-loss exponent of $2$, non-line-of-sight environments typically exhibit exponents between $2$ and $6$, and indoor line-of-sight environments can exhibit path-loss exponents smaller than $2$ when surrounding structures guide radio-frequency waves rather than allowing uniform spherical spreading (`Sec. 3.2.1`, p. 22, Equation 31).
- Because theoretical free-space and simple propagation models assume a limited number of reflectors and obstacles, complex real-world environments cannot be modeled purely theoretically and require empirical calibration to determine the RSS-to-range relationship (`Sec. 3.2.1`, p. 23).
