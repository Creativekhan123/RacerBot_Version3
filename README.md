# 🤖 Autonomous Racer Robot — Version 3 (MDF & BO Motor Edition)

[![Arduino](https://img.shields.io/badge/Platform-Arduino%20UNO-00979D?style=for-the-badge&logo=arduino&logoColor=white)](https://www.arduino.cc/)
[![Language](https://img.shields.io/badge/Language-C%2B%2B-blue?style=for-the-badge&logo=c%2B%2B)](https://isocpp.org/)
[![Live Demo](https://img.shields.io/badge/Live%20Demo-GitHub%20Pages-success?style=for-the-badge&logo=github)](https://creativekhan123.github.io/RacerBot_Version3/)
[![Documentation](https://img.shields.io/badge/Documentation-Interactive%20HTML-blueviolet?style=for-the-badge)](./Autonomous_Racer_Robot.html)
[![Sensors](https://img.shields.io/badge/Sensors-HC--SR04%20x3-green?style=for-the-badge)]()
[![Motors](https://img.shields.io/badge/Motors-1%3A48%20BO%20EMC%20x4-orange?style=for-the-badge)]()
[![Driver](https://img.shields.io/badge/Driver-L298N%20Dual%20H--Bridge-red?style=for-the-badge)]()
[![Power](https://img.shields.io/badge/Power-2x%2018650%20Li--Ion%20%2B%20Switch-yellow?style=for-the-badge)]()
[![Chassis](https://img.shields.io/badge/Chassis-Laser--Cut%20MDF%20%2B%203D%20Mount-informational?style=for-the-badge)]()

> **Teacher-friendly assembly, interactive 3D video guide (with Indian English classroom narration), wiring blueprint, CAD files, and Arduino code for building the Version 3 4WD Autonomous Racer Robot ("Fork Robot").**

---

## 📸 Project Showcase

<div align="center">
  <img src="Autonomous%20Racer%20Robot%20Poster.png" alt="Autonomous Racer Robot Version 3 — MDF Chassis, BO Motors, Yellow BO Wheels & 18650 Power" width="640" style="border-radius: 10px; box-shadow: 0 4px 20px rgba(0,0,0,0.15);" />
  <p><em>Version 3 Autonomous Racer Robot ("Fork Robot"): 125 × 180 mm laser-cut MDF chassis, 4× strong-magnet EMC BO motors bolted underneath with steel L-clamps, 4× 65 mm yellow BO wheels, cobalt-blue 3D-printed 3-way front ultrasonic sensor mount, Arduino UNO (front-center), L298N driver (mid-rear), and 2× DMEGC 18650 Li-Ion batteries in an enclosed switched holder (rear).</em></p>
</div>

---

## 📑 Table of Contents

- [Project Overview](#-project-overview)
- [Interactive Documentation & 3D Video Guide](#-interactive-documentation--3d-video-guide)
- [Downloadable CAD Files](#-downloadable-cad-files)
- [Hardware Components & Workshop Kit (17 Items)](#-hardware-components--workshop-kit-17-items)
- [Component Gallery](#-component-gallery)
- [Circuit & Wiring Guide](#-circuit--wiring-guide)
- [Assembly & Setup (9 Steps)](#-assembly--setup-steps)
- [Pre-Flight Testing Checklist](#-pre-flight-testing-checklist)
- [Safety & Battery Guidelines](#-safety--battery-guidelines)
- [Author & License](#-author--license)

---

## 🎯 Project Overview

The **Autonomous Racer Robot (Version 3 — MDF & BO Motor Edition)** is an intelligent, self-navigating 4WD STEM robotics kit built on an **Arduino UNO** using zero external libraries.

### Key Capabilities:
- **3-Way Real-Time Ultrasonic Perception**: Continuously scans **Left**, **Center**, and **Right** distances (`2–400 cm`) via three HC-SR04 sensors mounted inside a custom **cobalt-blue 3D-printed front bracket** (`front part.STL`).
- **Rigid Laser-Cut MDF 4WD Deck**: A `125 × 180 mm` laser-cut MDF baseplate (`Flat pattern - mdf base.DXF`) keeps all top electronics neatly organized while four **1:48 strong-magnet EMC BO motors** mount cleanly underneath with galvanized steel L-bracket clamps.
- **High-Capacity 2× 18650 Li-Ion Switched Power**: Two **DMEGC INR18650-29E (3.7V, 2900mAh)** cells in series (`7.4V` nominal) inside an enclosed holder with a sliding protective lid and built-in **ON/OFF slide switch**.
- **Interactive 3D Classroom Video Guide**: Built right into [`Autonomous_Racer_Robot.html`](./Autonomous_Racer_Robot.html) with 8 chapters, calm **Indian English teacher narration** (`en-IN-PrabhatNeural`) with 2–4 second pauses between topics, orbitable 3D assembly, animated pin-by-pin wiring, live Arduino code sync, and an autonomous obstacle-course demo.

---

## 🌐 Interactive Documentation & 3D Video Guide

Open **[`Autonomous_Racer_Robot.html`](./Autonomous_Racer_Robot.html)** (or [`index.html`](./index.html)) via a local web server or GitHub Pages:

- **Interactive 3D Build, Wiring & Code Guide**: Pause and drag the 3D scene anytime to inspect under-MDF BO motor clamps, wire routing, and sensor alignment.
- **Dark Mode & Light Mode** with mobile-friendly responsive layout and print-friendly handouts.
- **Interactive 3D STL/GLB & 2D DXF Preview Cards** with one-click CAD downloads.
- **One-Click Code Copy & `.ino` Download** (`autoracerl298n.ino`) plus persistent Pre-Flight Checklist.

---

## 📐 Downloadable CAD Files

| File | Type | Dimensions | Download |
| :--- | :--- | :--- | :--- |
| **Front Ultrasonic Sensor Mount** | 3D Printable (PLA / PETG) | `125 × 50 × 44.2 mm` | [`3D_Models/front part.STL`](./3D_Models/front%20part.STL) |
| **MDF 4WD Chassis Baseplate** | 2D Laser-Cut Pattern (3–5 mm MDF) | `125 × 180 mm` | [`3D_Models/Flat pattern - mdf base.DXF`](./3D_Models/Flat%20pattern%20-%20mdf%20base.DXF) |

---

## 🛒 Hardware Components & Workshop Kit (17 Items)

| # | Component | Specification | Qty | Source / Buy Link |
| :-: | :--- | :--- | :-: | :--- |
| 1 | **Arduino UNO R3** | ATmega328P, 5V, 16 MHz, 14 Digital I/O (6 PWM) | 1 | [Amazon India](https://www.amazon.in/Arduino-Uno-Rev3-SMD-A000073/dp/B00CL79U6S) |
| 2 | **HC-SR04 Ultrasonic Sensors** | 5V, 40 kHz, 2–400 cm range (Left, Center, Right) | 3 | [Amazon India](https://www.amazon.in/REES52-Ultrasonic-Distance-Sensor-Arduino/dp/B01FDI6AHS) |
| 3 | **DMEGC INR18650-29E Li-Ion Battery** | 3.7V, 2900mAh rechargeable 18650 cells (2S = 7.4V) | 2 | [Robu.in](https://robu.in/product/dmegc-inr18650-29e-3-7v-2900mah-li-ion-battery/) |
| 4 | **18650 × 2 Battery Holder with Cover & Switch** | Enclosed 2S series ABS box with sliding lid & ON/OFF switch | 1 | [Robu.in](https://robu.in/product/18650-x-2-battery-holder-with-cover-and-on-off-switch/) |
| 5 | **L298N Motor Driver Module** | Dual H-Bridge driver board (2A/ch, onboard 5V regulator) | 1 | [Robu.in](https://robu.in/product/l298n-2a-based-motor-driver-module-good-quality/) |
| 6 | **1:48 BO DC Gear Motors (Strong Magnet & EMC)** | Single-axis 1:48 BO motors with black EMC noise suppression | 4 | [Robu.in](https://robu.in/product/1a48-bo-motor-single-axis-black-strong-magnet-emc/) |
| 7 | **BO Motor Metal L-Bracket Clamps** | Galvanized steel under-MDF L-brackets with M3 mounting holes | 4 | [Probots.co.in](https://probots.co.in/bo-motor-clamp.html) |
| 8 | **Yellow BO Robot Wheels** | 65 mm yellow 5-spoke rim with high-grip black rubber tire | 4 | [Robu.in](https://robu.in/product/robot-smart-car-wheel-tyre-bo-motor/) |
| 9 | **MDF 4WD Robot Chassis Base** | Laser-cut `125 × 180 mm` wooden MDF deck (`3–5 mm` thick) | 1 | [Download DXF](./3D_Models/Flat%20pattern%20-%20mdf%20base.DXF) |
| 10 | **3D-Printed Front Ultrasonic Mount** | 3-way angled holder for 3× HC-SR04 sensors (`125 × 50 × 44.2 mm`) | 1 | [Download STL](./3D_Models/front%20part.STL) |
| 11 | **Multi-Color DuPont Jumper Wires** | 20 cm, 2.54 mm pitch Male-to-Male & Male-to-Female | ~30 | [Amazon India](https://www.amazon.in/Fly-Robo-Breadboard-Wires-10cm-Male-Female-Female-Female/dp/B0CYLN6Z17) |
| 12 | **Double-Sided Mounting Tape** | Heavy-duty acrylic/foam vibration-damping adhesive tape | 1 Roll | [Amazon India](https://www.amazon.in/NUOVI-Double-Sided-Heavy-Duty-Furniture-Decoration/dp/B0F2N1VTHD) |
| 13 | **M3 × 10mm Mounting Screws** | Grade 10.9 black-oxide hex CSK screws for boards & mount | As req. | [OnlyScrews.in](https://onlyscrews.in/products/m3-x-10mm-hex-allen-csk-high-tensile10-9-black-oxide-screw-dia-3mm-length-10mm) |
| 14 | **M3 × 30mm Nut Bolts and Washers (10 Pcs)** | Long M3 × 30 mm bolts, nuts & washers for BO motors & clamps | 1 Pack | [Amazon India](https://www.amazon.in/Mifra-electronics-30mm-Bolts-Washers/dp/B0CMGL269G) |
| 15 | **INVENTO 40 pcs M3 Nuts** | Zinc-plated M3 metric hex nuts (pack of 40) | 1 Pack | [Amazon India](https://www.amazon.in/Invento-Nuts-Zinc-Plated-Projects/dp/B073ZB26FN) |
| 16 | **Solderless 400 Pin Breadboard** | Half-size 400-tie-point prototyping & 5V/GND bus board | 1 | [Robu.in](https://robu.in/product/solderless-400-pin-breadboard-normal-quality-without-packing/) |
| 17 | **Two in One Screw Driver** | Taparia 810 reversible steel Phillips (+) & flat-head (−) driver | 1 | [Robu.in](https://robu.in/product/taparia-810-steel-two-in-one-screw-driver-green-and-silver/) |

---

## 📸 Component Gallery

<table align="center">
  <tr>
    <td align="center" width="50%">
      <img src="arduino_Uno.png" width="280" /><br/>
      <strong>Arduino UNO R3</strong><br/>
      <em>Central Microcontroller &middot; Brain</em>
    </td>
    <td align="center" width="50%">
      <img src="ultrasonic_sensor.png" width="280" /><br/>
      <strong>HC-SR04 Ultrasonic Sensors &times;3</strong><br/>
      <em>3-Way Distance Radar (Left / Center / Right)</em>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <img src="DMEGC%20Lithium%20Battery.png" width="280" /><br/>
      <strong>DMEGC INR18650-29E Li-Ion &times;2</strong><br/>
      <em>3.7V 2900mAh Cells (7.4V Series)</em>
    </td>
    <td align="center" width="50%">
      <img src="Battery%20Holder%20with%20Switch.png" width="280" /><br/>
      <strong>18650 &times; 2 Holder with Cover &amp; Switch</strong><br/>
      <em>Enclosed Series Case with ON/OFF Switch</em>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <img src="L298_Motor_Driver.jpg" width="280" /><br/>
      <strong>L298N Motor Driver Module</strong><br/>
      <em>Dual H-Bridge Motor Driver (2A / Channel)</em>
    </td>
    <td align="center" width="50%">
      <img src="BO_Motors.png" width="280" /><br/>
      <strong>1:48 BO DC Gear Motors &times;4</strong><br/>
      <em>Strong Magnet + Black EMC Noise Suppression</em>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <img src="bo_clamp.jpg" width="280" /><br/>
      <strong>BO Motor Metal L-Bracket Clamps &times;4</strong><br/>
      <em>Galvanized Steel Under-MDF Mounts</em>
    </td>
    <td align="center" width="50%">
      <img src="BO_Wheel.jpg" width="280" /><br/>
      <strong>Yellow 65 mm BO Wheels &times;4</strong><br/>
      <em>5-Spoke Yellow Rim + Treaded Rubber Tire</em>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <img src="mdf_base_preview.svg" width="280" /><br/>
      <strong>Laser-Cut MDF 4WD Chassis Base</strong><br/>
      <em>125 &times; 180 mm DXF Pattern</em>
    </td>
    <td align="center" width="50%">
      <img src="breadboard_400pin.svg" width="280" /><br/>
      <strong>Solderless 400 Pin Breadboard</strong><br/>
      <em>Shared 5V / GND &amp; Signal Bus</em>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <img src="m3_30mm_screws.png" width="240" /><br/>
      <strong>M3 &times; 30mm Bolts, Nuts &amp; Washers</strong><br/>
      <em>BO Motor Gearbox Through-Fasteners</em>
    </td>
    <td align="center" width="50%">
      <img src="m3_hex_nuts.png" width="240" /><br/>
      <strong>INVENTO 40 pcs M3 Nuts</strong><br/>
      <em>Zinc-Plated M3 Hex Nuts</em>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <img src="m3_csk_screws.jpg" width="240" /><br/>
      <strong>M3 &times; 10mm CSK Screws</strong><br/>
      <em>Board &amp; Front Mount Mounting Hardware</em>
    </td>
    <td align="center" width="50%">
      <img src="screwdriver_2in1.jpg" width="240" /><br/>
      <strong>Two in One Screw Driver</strong><br/>
      <em>Taparia 810 Reversible Workshop Tool</em>
    </td>
  </tr>
</table>

---

## 🔌 Circuit & Wiring Guide

<div align="center">
  <img src="circuit_image.png" alt="Autonomous Racer Robot Full Circuit Diagram" width="760" />
</div>

### 1. Ultrasonic Sensor Connections (HC-SR04)

| Sensor | VCC | GND | TRIG | ECHO |
| :--- | :---: | :---: | :---: | :---: |
| **Left Ultrasonic** | Arduino `5V` (via breadboard) | Arduino `GND` | `D2` | `D3` |
| **Center Ultrasonic** | Arduino `5V` (via breadboard) | Arduino `GND` | `D4` | `D5` |
| **Right Ultrasonic** | Arduino `5V` (via breadboard) | Arduino `GND` | `D6` | `D7` |

### 2. L298N Motor Driver & 4WD Parallel BO Motors

| L298N Pin / Terminal | Function | Connects To |
| :--- | :--- | :--- |
| **`IN1`** | Left Motors PWM Speed | Arduino `D9` |
| **`IN2`** | Left Motors Direction | Arduino `D8` |
| **`IN3`** | Right Motors PWM Speed | Arduino `D11` |
| **`IN4`** | Right Motors Direction | Arduino `D12` |
| **`ENA` & `ENB`** | Channel Enables | **Keep onboard 5V jumper caps fitted** |
| **`OUT1` & `OUT2`** | Left 2WD Parallel Output | 2× Left BO Motors wired in parallel |
| **`OUT3` & `OUT4`** | Right 2WD Parallel Output | 2× Right BO Motors wired in parallel |

### 3. Power Supply Connections (Switched 18650 × 2)

| Source / Terminal | Destination | Voltage | Notes |
| :--- | :--- | :---: | :--- |
| **18650 Holder Red (+)** | L298N `12V / VMS (+)` | `+7.4V` (2S) | Keep holder switch **OFF** while wiring! |
| **18650 Holder Black (−)** | L298N `GND (−)` | `0V` | Battery ground reference |
| **L298N `GND (−)`** | Arduino `GND` | `GND` | **CRITICAL**: Required common ground |
| **L298N `5V Out`** | Arduino `5V / VIN` | `5V` | Regulated logic supply for Arduino UNO |

---

## 🔨 Assembly & Setup Steps

1. **Prepare Laser-Cut MDF Chassis**: Lay out the `125 × 180 mm` MDF plate (`Flat pattern - mdf base.DXF`) and plan the front-to-rear layout: 3D sensor holder at front, Arduino UNO front-center, L298N mid-rear, and switched 18650 holder across the rear edge.
2. **Bolt 4× BO Motors & Steel L-Clamps Underneath**: Mount the four 1:48 BO motors beneath the four MDF corners using galvanized steel L-bracket clamps, M3 × 30 mm bolts, M3 × 10 mm screws, and M3 nuts (gearboxes outward, silver cans inward). Press-fit all four 65 mm yellow BO wheels firmly onto the shafts.
3. **Mount Arduino UNO & L298N Driver**: Fasten the Arduino UNO front-center (USB-B facing right, digital pins facing rear toward L298N) and mount the L298N mid-rear (black heatsink facing rear battery box, screw terminals/IN pins facing forward).
4. **Install 3D-Printed Front Mount & 3× HC-SR04 Sensors**: Bolt `front part.STL` onto the front edge of the MDF base and slide all three HC-SR04 ultrasonic sensors in from behind so their twin transducers fit cleanly through the 6 circular cutouts.
5. **Wire Ultrasonic Sensors (`D2–D7`)**: Use the 400-pin solderless breadboard and DuPont jumpers to share Arduino `5V` and `GND` across all 3 sensors, then wire Left (`D2/D3`), Center (`D4/D5`), and Right (`D6/D7`).
6. **Wire BO Motors & L298N Logic (`D8–D12`)**: Wire left BO motors in parallel to `OUT1/OUT2`, right BO motors in parallel to `OUT3/OUT4`, keep `ENA/ENB` jumpers fitted, and connect `IN1→D9`, `IN2→D8`, `IN3→D11`, `IN4→D12`.
7. **Mount Switched 18650 Battery Holder**: With the switch **OFF**, stick the 18650 × 2 holder across the rear deck using double-sided tape, wire Red (+) to L298N `12V`, Black (−) to L298N `GND`, link L298N `GND` ↔ Arduino `GND`, and insert 2× DMEGC 18650 cells.
8. **Upload Arduino Program**: Connect Arduino UNO via USB, open [`autoracerl298n.ino`](./autoracerl298n.ino) in Arduino IDE, select **Arduino UNO**, and click **Upload**.
9. **Field Test**: Place the robot on an open floor, slide the 18650 battery holder switch to **ON**, and watch it cruise smoothly at PWM `255` and steer around obstacles automatically!

---

## ✅ Pre-Flight Testing Checklist

- [ ] 18650 battery holder switch was **OFF** during wiring and polarity (`+` Red, `−` Black) is verified
- [ ] Arduino UNO powers on (green LED lit) and L298N power LED is lit steadily
- [ ] Common ground connected between L298N `GND` and Arduino `GND`
- [ ] All 4 BO gear motors securely fastened underneath MDF via steel L-clamps & M3 bolts/nuts
- [ ] All 4 yellow 65 mm BO wheels spin freely without rubbing the MDF deck
- [ ] All 3 HC-SR04 sensors seated firmly in the blue 3D-printed mount and reporting accurate distances on Serial Monitor (`D2–D7`)
- [ ] Both left BO motors (`OUT1/2`) and both right BO motors (`OUT3/4`) spin forward when commanded
- [ ] Robot cruises forward (`255, 255`), pivots right when Left `< 17 cm`, pivots left when Right `< 17 cm`, and chooses the wider lane when Front `< 15 cm`

---

## ⚠️ Safety & Battery Guidelines

- **Switch OFF While Wiring**: Always slide the 18650 holder switch to **OFF** before connecting or adjusting wires.
- **Polarity Warning**: Never reverse battery `+` / `−` polarity — doing so will immediately damage the L298N module.
- **Common Ground Requirement**: Always keep L298N `GND` connected to Arduino `GND`.
- **Voltage Separation**: Never connect `7.4V` directly to Arduino `5V` or digital I/O pins.
- **Safe Testing Area**: Test on a flat, open floor away from stairs or table edges.

---

## 👤 Author & License

- **Author**: Mohd Zeeshan ([@Creativekhan123](https://github.com/Creativekhan123))
- **Repository**: [Creativekhan123/RacerBot_Version3](https://github.com/Creativekhan123/RacerBot_Version3)
- **License**: [MIT License](LICENSE) — Free for educational, student, and personal use.
