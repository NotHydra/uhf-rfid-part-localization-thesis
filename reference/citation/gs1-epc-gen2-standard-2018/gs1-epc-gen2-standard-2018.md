# Reference: gs1-epc-gen2-standard-2018

## 1. Bibliographic Metadata

| Parameter | PDF-Grounded Value |
|---|---|
| **Citation Key** | `gs1-epc-gen2-standard-2018` |
| **Document Name** | *EPC™ Radio-Frequency Identity Protocols Generation-2 UHF RFID Standard* (PDF pp. 1–2) |
| **Document Description** | Specification for RFID air-interface communications at 860 MHz–960 MHz (PDF pp. 1–2) |
| **Copyright Holder** | GS1 AISBL (p. 2) |
| **Version and Status** | Release 2.1, Ratified (PDF pp. 1–2) |
| **Document Date** | July 2018 (PDF pp. 1–2) |
| **PDF Length** | 157 pages |
| **Copyright Statement** | © 2018 GS1 AISBL (p. 2) |
| **Official Standard URL** | https://www.gs1.org/standards/epc-rfid/uhf-air-interface-protocol |

## 2. Standard Citation (Harvard Style)

> GS1, 2018. *EPC™ Radio-Frequency Identity Protocols Generation-2 UHF RFID Standard: Specification for RFID Air Interface Protocol for Communications at 860 MHz–960 MHz, Release 2.1, Ratified Standard*. Brussels: GS1 AISBL. https://www.gs1.org/standards/epc-rfid/uhf-air-interface-protocol.

## 3. Source-Supported Summary

- The protocol defines physical and logical requirements for a passive-backscatter, interrogator-talks-first RFID system operating from 860 MHz to 960 MHz. Passive tags obtain their operating energy from the interrogator RF signal and respond by modulating their antenna reflection coefficient (Introduction, p. 7).
- The inventory command set includes `Query`, `QueryAdjust`, `QueryRep`, `ACK`, and `NAK`. A `Query` carries the slot-count parameter $Q$, and participating tags select a random value from 0 through $2^Q-1$ for their slot counters (Section 6.3.2.10, p. 58).
- $Q$ is an integer from 0 through 15. The interrogator may use `QueryAdjust` to increment or decrement it, and Annex D supplies an informative example algorithm for choosing $Q$ (Section 6.3.2.10, p. 58; Annex D, p. 141).
- An inventory round operates in one of four sessions. After a successful query-response exchange, a subsequent `QueryAdjust` or `QueryRep` causes the identified tag to invert its inventoried flag between A and B and return to the ready state (Sections 6.3.2.8 and 6.3.2.10, pp. 57–58).
