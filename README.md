# picam2w
A pocket digital camera based on Raspberry Pi Zero for capturing some vintage styles.

## About
PiCam2W is a custom digital camera featuring Raspberry Pi Zero 2W, a 4.2in e-ink display, Raspberry Pi Camera Module 3, a custom PCB bringing all components together, a custom enclosure with a lanyard, stickers, and some other electronic components. It is made for capturing some quick & different styles of images, featuring it as a cool, polished, DIY project. PiCam2W is made from scratch using KiCad, Onshape, and VS Code.

## Project Glimpse
1. PCB schematic in KiCad

    <img src="Assets/Screenshot-2026-12-12-113645.png" alt="PCB schematic in KiCAD" width="550">
    <br><br>

2. PCB layout in KiCAD

    <img src="Assets/Screenshot-2026-12-12-113727.png" alt="PCB layout in KiCAD" width="550">
    <br><br>

3. 3D view of PCB in KiCAD (Front)

    <img src="Assets/Screenshot-2026-12-12-113856.png" alt="3D view of PCB in KiCAD (Front)" width="550">
    <br><br>

4. 3D view of PCB in KiCAD (Back)

    <img src="Assets/Screenshot-2026-12-12-114740.png" alt="3D view of PCB in KiCAD (Back)" width="550">
    <br><br>

5. 3D view of raytraced PCB in KiCAD (Front)

    <img src="Assets/Screenshot-2026-12-12-114456.png" alt="3D view of raytraced PCB in KiCAD (Front)" width="550">
    <br><br>

6. 3D view of raytraced PCB in KiCAD (Back)

    <img src="Assets/Screenshot-2026-12-12-114813.png" alt="3D view of raytraced PCB in KiCAD (Back)" width="550">
    <br><br>

7. PiCam2W enclosure in Onshape (Front)

    <img src="Assets/Screenshot-2026-12-12-114952.png" alt="PiCam2W enclosure in Onshape (Front)" width="550">
    <br><br>

8. PiCam2W enclosure in Onshape (Back)

    <img src="Assets/Screenshot-2026-12-12-115110.png" alt="PiCam2W enclosure in Onshape (Back)" width="550">
    <br><br>

9. PiCam2W overall in Onshape (Front)

    <img src="Assets/Screenshot-2026-12-12-115252.png" alt="PiCam2W overall in Onshape (Front)" width="550">
    <br><br>

10. PiCam2W overall in Onshape (Back)

    <img src="Assets/Screenshot-2026-12-12-115409.png" alt="PiCam2W overall in Onshape (Back)" width="550">
    <br><br>

11. Firmware in Code

    <img src="Assets/Screenshot-2026-12-12-115645.png" alt="Firmware in Code" width="550">
    <br><br>

12. Blender-rendered image of the PCB (Front)

    <img src="Assets/PiCam2W_PCB_Render_Front.png" alt="Blender rendered image of the PCB (Front)" width="550">
    <br><br>

13. Blender-rendered image of the PCB (Back)

    <img src="Assets/PiCam2W_PCB_Render_Back.png" alt="Blender rendered image of the PCB (Back)" width="550">
    <br><br>

14. Blender-rendered image of PiCam2W (Front)

    <img src="Assets/PiCam2W_Overall_Render_Front.png" alt="Blender rendered image of PiCam2W (Front)" width="550">
    <br><br>

15. Blender-rendered image of PiCam2W (Back)

    <img src="Assets/PiCam2W_Overall_Render_Back.png" alt="Blender rendered image of PiCam2W (Back)" width="550">
    <br><br>

## Repository Structure
```text
picam2w/
├── Art/
├── Assets/
├── Firmware/
├── Hardware/
│   ├── CAD/
|   |   ├── Collective/
|   |   └── Enclosure/
│   └── PCB/
│       ├── 3D-Models/
│       └── Fabrication/
├── BOM.csv
├── LICENSE
└── README.md
```
- Art/ includes sticker files, and Assets/ has project images
- Firmware/ has all the necessary firmware to flash your PiCam2W Raspberry Pi Zero 2W with.
- Hardware/CAD/Collective/ has a .step file of the overall PiCam2W design along with some additional 3d models used.
- Hardware/CAD/Enclosure/ serves the .step files for the enclosure along with the assembly.
- Hardware/PCB/ includes .kicad files which can be used to directly edit the PCB and schematic in KiCAD.
- Hardware/PCB/3D-Models/ has all the additional 3d models attached with footprints of PCB components.
- Hardware/PCB/Fabrication/ includes all the files required to get the PiCam2W PCB fabricated. (Recommended to print only the bare board and hand-solder the components)
- Hope it helps with navigating through the repository!

## View live in Onshape
1. To view the Picam2W enclosure in Onshape, click [here!](https://cad.onshape.com/documents/237e0f530591f073aa084485/w/e6452f07190e13bea523a89b/e/7bd93aa2fafda8b71c0cf963)
2. To view the PiCam2W overall in Onshape, click [here!](https://cad.onshape.com/documents/cf75d45883d1cc72a180fb45/w/f6ce5edcc565abddf2600582/e/563627e4d5ea1d0f94ec6c4d)

## How to get your own PiCam2W?
1. Download the following (.step) files:
    - [PiCam2W-Enclosure-Top.step](Hardware/CAD/Enclosure/PiCam2W-Enclosure-Top.step)
    - [PiCam2W-Enclosure-Bottom.step](Hardware/CAD/Enclosure/PiCam2W-Enclosure-Bottom.step)
    - [PiCam2W-Enclosure-PCB-Supports.step](Hardware/CAD/Enclosure/PiCam2W-Enclosure-PCB-Supports.step)
2. Go to your 3D printing service website and get a print with the specs mentioned further below in the README.
3. Download the KiCAD PCB project files i.e. [.kicad_sch](Hardware/PCB/PiCam2W.kicad_sch), [.kicad_pcb](Hardware/PCB/PiCam2W.kicad_pcb) and [.kicad_pro](Hardware/PCB/PiCam2W.kicad_pro)
4. Import these files into KiCAD and edit them as you want!
5. Export the fabrication files required by your fabrication service. This may include gerber.zip, pick_and_place.csv, bom.csv, etc. Make sure there are no DRC errors while exporting.
6. Upload the gerber.zip as well as the fabrication files to your fabricator's service and use the specifications mentioned below. Fabricator recommended: [JLCPCB](https://jlcpcb.com).
7. Order the components and other required materials mentioned in [bill of materials](BOM.csv).
8. After you get your components, solder them on your PCB!
9. Use a multimeter to check the functioning of the components.
10. Download [Firmware .zip](Firmware/picam2w_fw.zip).
11. Follow the steps below to complete setting up the firmware:

    ---

    **1. Flash the SD card**<br>
    1. Open Raspberry Pi Imager and choose your Pi model, Raspberry Pi OS (Lite is fine), and the SD card.
    2. Click **Next**, then **Edit Settings**.
    3. Under **General**, set the username to `pi` and choose a password.
    4. Enter your Wi-Fi name and password.
    5. Under **Services**, tick **Enable SSH**.
    6. Save, write the card, then put it in the Pi and power it on.

    ---

    **2. Copy the firmware to the Pi**<br>
    From your PC, in the folder containing `picam2w.zip`:
    ```
    scp picam2w.zip pi@<pi-ip>:~
    ```
    If you don't know the Pi's IP yet, use `raspberrypi.local` in its place (or the hostname you set in Imager), or check your router's list of connected devices.<br>

    ---

    **3. Install**<br>
    Connect to the Pi (`ssh pi@<pi-ip>`) and run:
    ```
    sudo apt install -y unzip
    unzip picam2w.zip
    cd picam2w
    sudo bash install_picam2w.sh
    ```
    The Pi needs internet during the install. When asked, answer `y` to reboot.

    ---

    **4. Done**<br>
    After the reboot, the firmware starts by itself every time the Pi powers on. To view the photos, open `http://<pi-ip>` in a browser on the same Wi-Fi. To find the Pi's IP address, run `hostname -I` on the Pi.
    
    ---

12. Once done with the firmware, mount your components using the screws and the printed PCB supports.
13. Now mount the PCB in the enclosure. Ensure it fits well and then, using the printed PCB mount supports and superglue, stick it firmly in the enclosure and close the enclosure.
14. Get the stickers printed and paste them onto the enclosure as you wish! The sheet is shown below :p <br><br>
    <img src="Art/PiCam2W-Sticker-Sheet.png" alt="PiCam2W Sticker Sheet" width="350">
15. If you wish to go with a lanyard for PiCam2W, make sure to order it right away and attach it through the hollows in the corner of the enclosure!
16. Go capture your first PiCam2W shot!!

## Fabrication Specs
1. 3D Print:
    - Printer: 0.2mm Standard Quality
    - Material: PLA
    - Color: Orange & White (Or as you wish!)
    - Infill: 30%

2. PCB:
    - Layers: 2 Layers
    - Base material: FR4
    - Board Thickness: 1.6mm
    - Solder Mask Color: Choose any
    - Silkscreen Color: Choose any that contrasts well with the solder mask color
    - Finish: HASL (With lead)
    - Via Covering: Untented

3. Sticker Sheet:
    - Color: CMYK
    - Sheet: Landscape (A5)

## [BOM](BOM.csv) as a table
| Sr. No. | Item                                                     | Quantity | Price (USD) | Total Price (USD) | Link                                                                                              |
|---------|----------------------------------------------------------|----------|-------------|-------------------|---------------------------------------------------------------------------------------------------|
| 1       | Raspberry Pi Zero 2W                                     | 1        | 33          | 33                | https://amzn.in/d/03jBkdap                                                                        |
| 2       | Raspberry Pi Camera Module 3                             | 1        | 55          | 55                | https://amzn.in/d/0fB4pr1F                                                                        |
| 3       | Waveshare 4.2 Inch E-Paper Display Module                | 1        | 62          | 62                | https://amzn.in/d/0dxy7ERz                                                                        |
| 4       | 64GB SD Card                                             | 1        | 18          | 18                | https://amzn.in/d/0a1soXKY                                                                        |
| 5       | 2000 mAh LiPo Battery (523450)                           | 2        | 4           | 8                 | https://amzn.in/d/05uSg3xP                                                                        |
| 6       | PowerBoost 1000 Charger - Rechargeable 5V Lipo USB Boost | 1        | 34          | 34                | https://robu.in/product/adafruit-powerboost-1000-charger-rechargeable-5v-lipo-usb-boost-1a-1000c/ |
| 7       | Slide SPDT Switch                                        | 1 Pack   | 1.5         | 1.5               | https://amzn.in/d/0hQE0viR                                                                        |
| 8       | 12mm Push Button                                         | 1 Pack   | 2           | 2                 | https://robu.in/product/tactile-push-button-switch-assorted-kit-25-pcs/                           |
| 9       | 40-pin (2x20) GPIO header 2.54 mm pitch                  | 1 Pack   | 1           | 1                 | https://robu.in/product/2-54mm-pitch-40-pin-male-double-row-2x20-pin-header-strip-breakable-2pcs/ |
| 10      | 0.1uF Ceramic Capacitor                                  | 1 Pack   | 2           | 2                 | https://amzn.in/d/0iv45Hkc                                                                        |
| 11      | 220uF Electrolytic Capacitor                             | 1 Pack   | 2           | 2                 | https://amzn.in/d/02y1RiZV                                                                        |
| 12      | M2.5 x 6mm screw                                         | 1 Pack   | 2           | 2                 | https://amzn.in/d/00oW1D0Q                                                                        |
| 13      | M2.5 x 8mm screw                                         | 1 Pack   | 4           | 4                 | https://amzn.in/d/08vi7ZgP                                                                        |
| 14      | M2 x 4mm screw                                           | 1 Pack   | 2.5         | 2.5               | https://amzn.in/d/0gD0PdMo                                                                        |
| 15      | Custom PCB                                               | 5 (MOQ)  | 10          | 10                | https://jlcpcb.com                                                                                |
| 16      | Custom Enclosure (PLA 100gm)                             | 1        | 9           | 9                 | https://robu.in                                                                                   |
| 17      | Basic Tools and Supplies (Optional)                      | 1        | 17          | 17                | https://amzn.in/d/08UVxNFR                                                                        |
| 18      | Lanyard (Optional)                                       | 1        | 2           | 2                 | https://amzn.in/d/00Mh3uK8                                                                        |
| 19      | Custom Sticker Sheet Print (Optional)                    | 1        | ~2          | ~2                | Any local store or https://www.canva.com/                                                         |
|         | Shipping and Taxes                                       |          |             | 22                |                                                                                                   |
|         | Total                                                    |          |             | 289               |                                                                                                   |

## License
[MIT](LICENSE)- Use, modify, share as you like!

## Notes
- If ya'll like this project, make sure to see my other projects [Carbon Deck](https://github.com/vd-sh/carbon-deck), [Tab Mount](https://github.com/vd-sh/tab-mount), or [Book Stand](https://github.com/vd-sh/book-stand)
- Or simply visit my [profile](https://github.com/vd-sh) to see the latest projects :)
