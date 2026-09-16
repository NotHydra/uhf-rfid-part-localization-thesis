# Reference: iannizzotto-dkk-2022

## 1. Bibliographic Metadata

| Parameter | PDF-Grounded Value |
|---|---|
| **Citation Key** | `iannizzotto-dkk-2022` |
| **Source Title** | *A Perspective on Passive Human Sensing with Bluetooth* (p. 1) |
| **Authors** | Giancarlo Iannizzotto, Miryam Milici, Andrea Nucita, and Lucia Lo Bello (p. 1) |
| **Publication** | *Sensors*, Volume 22, Article 3523 (p. 1) |
| **Publication Date** | 5 May 2022 (p. 1) |
| **PDF Length** | 20 pages |
| **DOI** | [10.3390/s22093523](https://doi.org/10.3390/s22093523) (p. 1) |
| **Access and License Statement** | Open access under the Creative Commons Attribution 4.0 license (p. 1) |

## 2. Standard Citation (Harvard Style)

> Iannizzotto, G., Milici, M., Nucita, A. and Lo Bello, L., 2022. A Perspective on Passive Human Sensing with Bluetooth. *Sensors*, 22, 3523. https://doi.org/10.3390/s22093523.

## 3. Source-Supported Summary

- Wireless RSSI measurements contain environmental noise and device-originated fluctuations that motivate a preprocessing stage (Section 4, p. 10).
- An alpha-trimmed mean sorts the RSSI values within a sliding window, removes a symmetric number of extreme observations, and averages the retained observations (Section 4, p. 10).
- Equation (5) uses the ceiling of the product between the trimming proportion and the sample count, and constrains the trimming proportion to the interval from zero through one-half (Section 4, p. 10).
- The source discusses the alpha-trimmed mean in Bluetooth passive sensing; it does not prescribe a 20 percent trimming proportion or a two-to-three-second window for UHF RFID localization (Section 4, p. 10).

---

## 4. Key Mathematical Formulations (Verbatim Equations)

### Alpha-Trimmed Mean Formulation (Equation 5, p. 10)

$$\overline{\mathrm{RSSI}}_k = \frac{1}{n - 2k}\sum_{i=k+1}^{n-k}\mathrm{RSSI}_{(i)}$$

where:
- $n$ is the total number of RSSI samples collected within the time window.
- $\mathrm{RSSI}_{(i)}$ represents the ordered sequence of RSSI observations such that $\mathrm{RSSI}_{(1)} \le \mathrm{RSSI}_{(2)} \le \dots \le \mathrm{RSSI}_{(n)}$.
- $k = \lceil n \cdot \alpha \rceil$ specifies the integer number of extreme observations trimmed symmetrically from each distribution tail.
- $\alpha$ is the trimming proportion parameter constrained to $0 < \alpha < 0{,}5$.
