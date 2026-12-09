# Reference: pereira-2025

## 1. Bibliographic Metadata

| Parameter | PDF-Grounded Value |
|---|---|
| **Citation Key** | `pereira-2025` |
| **Source Title** | *Long-Range RFID Indoor Positioning System for an Autonomous Wheelchair* (p. 1) |
| **Author** | João S. Pereira (p. 1) |
| **Publication** | *Sensors*, Volume 25, Article 2542 (p. 1) |
| **Publication Date** | 17 April 2025 (p. 1) |
| **PDF Length** | 28 pages |
| **DOI** | [10.3390/s25082542](https://doi.org/10.3390/s25082542) (p. 1) |
| **Access and License Statement** | Open access under the Creative Commons Attribution 4.0 license (p. 1) |

## 2. Standard Citation (Harvard Style)

> Pereira, J.S., 2025. Long-Range RFID Indoor Positioning System for an Autonomous Wheelchair. *Sensors*, 25, 2542. https://doi.org/10.3390/s25082542.

## 3. Source-Supported Summary

- The implemented positioning system uses passive UHF RFID tags, RFID readers, and directional antennas for indoor positioning (Sections 1 and 3, pp. 1 and 10-12).
- Received power is represented with a log-distance path-loss model containing a reference power, path-loss exponent, reference distance, and Gaussian shadowing term (Equation 1, p. 14).
- Algebraic inversion of the received-power model produces a distance estimate from the measured RSSI value (Section 5.1, p. 14).
- Known RFID anchor coordinates and RSSI-derived distances define a system of nonlinear circle equations for the unknown tag coordinate (Equation 2, p. 14).
- Equation 8 prints ${xy}_{\text{real}}$ in its second coordinate term, while the accompanying definition names $y_{\text{real}}$ and Equation 12 uses $y_{\text{real}}$ (p. 18).
- Its experimental model uses two RFID antennas and a custom curve-intersection method; it does not demonstrate a three-anchor linear least-squares solver (Sections 5.1 through 5.5, pp. 14-18).
- In controlled non-metallic reading tests with passive tags on a 1 m plastic table, the maximum reading range reached 12 m while accuracy degraded beyond 8 m due to increased RSSI fluctuations (Section 4.2).
- Under ideal preliminary conditions the RSSI model reported an average error of 0.5 m (Section 5.3), whereas in controlled 10 × 10 m indoor validation the static-antenna RSSI-only baseline reported an average error of 1.0 m compared to 0.49 m with AoA-enhanced positioning (Section 7).

---

## 4. Key Mathematical Formulations (Verbatim Equations)

### Log-Distance Path Loss Model (Equation 1, p. 14)

$$P_r(d) = P_r(d_0) - 10n \log_{10}\left(\frac{d}{d_0}\right) + X_\sigma$$

where:
- $P_r(d)$ is the received signal power at distance $d$ (in dBm).
- $P_r(d_0)$ is the received power at reference distance $d_0$ (typically $d_0 = 1\text{ m}$).
- $n$ is the path loss exponent characterizing the propagation environment.
- $X_\sigma$ represents zero-mean Gaussian distributed shadow fading.

### Distance Inversion Formula (Section 5.1, p. 14)

$$d = d_0 \cdot 10^{\frac{P_r(d_0) - P_r(d)}{10n}}$$

### Non-Linear Circle Equations for 2D Trilateration (Equation 2, p. 14)

$$(x - x_i)^2 + (y - y_i)^2 = d_i^2$$

where $(x_i, y_i)$ are the known 2D coordinates of the $i$-th anchor/antenna, and $d_i$ is the estimated radial distance.

### 2D Euclidean Positioning Error (Equation 8, p. 18)

$$E = \sqrt{(x' - x_{\text{real}})^2 + (y' - {xy}_{\text{real}})^2}$$

The text following Equation 8 defines $(x', y')$ as estimated coordinates and $(x_{\text{real}}, y_{\text{real}})$ as actual coordinates, despite the printed second term.
