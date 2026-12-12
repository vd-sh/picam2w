>**23 November 2026** <br>
>**Journal 1** <br>
>**~1 hr 5 mins** <br><br>
>Made the very first sketch of the camera in my notebook. The idea is a small pocket camera built around a Raspberry Pi Zero, with an e-paper screen on the back, one big shutter button and a power switch. Nothing more. The nice thing about e-paper is that it only does black-and-white dots, so every photo gets a grainy, vintage look with no effort. Drew the front and back views a few times, with the lens in one corner and a lanyard hole in the other. Looks messy but ig it will turn out good once designed.
>
><img src="Assets/Journal-Images/Screenshot-2026-12-12-150956.png" alt="Joural Entry 1a" width="500">
>
---
>**23 November 2026** <br>
>**Journal 2** <br>
>**~1 hr 20 mins**
>- Compared a few boards that could be the brain of the camera.
>- ESP32-CAM is very cheap, but the photo quality is poor, and I did not like how limited it is.
>- Pi Zero 2W has a proper camera port, Wi-Fi to see the photos on my phone, and I can write the firmware in Python. Going with this one.
>- The Zero 2W I want does not come with the header soldered, so a separate 40-pin header will be needed.
>
><img src="Assets/Journal-Images/Screenshot-2026-12-12-151337.png" alt="Joural Entry 2a" width="500">
>
---
>**24 November 2026** <br>
>**Journal 3** <br>
>**~1 hr 15 mins** <br><br>
>Looked into camera modules. The HQ camera is nice, but it is big and needs a separate lens, which kills the pocket idea. Raspberry Pi Camera Module 3 is small, has 12 MP and autofocus, and it works with the Picamera2 library, so no weird driver stuff. Picked that. Also checked the pin and cable situation since the Zero has a smaller camera port than the bigger Pis.
>
><img src="Assets/Journal-Images/Screenshot-2026-12-12-151740.png" alt="Joural Entry 3a" width="500">
>
---
>**24 November 2026** <br>
>**Journal 4** <br>
>**~1 hr 30 mins**
>- Searched e-paper displays: 2.9", 4.2", 5.83" and 7.5" from Waveshare.
>- Read how the refresh works. A full refresh takes a couple of seconds, which is totally fine for showing a photo after the shot.
>- 2.9" felt too small for a photo and the bigger ones would make the body too large. 4.2" (400 x 300) is the sweet spot.
>- Found the Waveshare demo code and noted the driver name for this model (epd4in2) so I know the SPI pins it needs.
>
><img src="Assets/Journal-Images/Screenshot-2026-12-12-152049.png" alt="Joural Entry 4a" width="500">
>
---
>**24 November 2026** <br>
>**Journal 5** <br>
>**~1 hr 25 mins** <br><br>
>Pi Zero 2W can pull quite a bit when the camera is running, so I needed a proper boost converter and not just a random one. PowerBoost 1000C gives 5V at 1A, charges the LiPo through USB and also has an LBO pin that goes low when the battery is low, which I can read from a GPIO for a low battery warning. For the battery I will use two thin 523450 cells together instead of one, so it lasts longer on a day out.
>
><img src="Assets/Journal-Images/Screenshot-2026-12-12-152209.png" alt="Joural Entry 5a" width="500">
>
><img src="Assets/Journal-Images/Screenshot-2026-12-12-152259.png" alt="Joural Entry 5b" width="500">
>
---
>**25 November 2026** <br>
>**Journal 6** <br>
>**~1 hr 10 mins** <br><br>
>Spent time finding where to actually buy everything. Checked Amazon for the Pi, camera, display, SD card, batteries and screws, and Robu for the PowerBoost, buttons and headers. Several things were out of stock or had silly prices, still I had to select prices marked very high than what it should usually because most components were out of stock.
>
><img src="Assets/Journal-Images/Screenshot-2026-12-12-152728.png" alt="Joural Entry 6a" width="500">
>
---
>**25 November 2026** <br>
>**Journal 7** <br>
>**~1 hr 35 mins** <br><br>
>Drafted the first BOM in a spreadsheet with item, quantity, price in USD and link. The first total went above what I wanted, so I went through it line by line. Swapped some parts for cheaper packs, dropped a few extras, and moved the optional stuff (tools, lanyard) to its own rows so people can skip them. Ultimately the total price is way beyond expectations just due to the expensive Adafruit booster, raspi and the cam module 3.
---
>**25 November 2026** <br>
>**Journal 8** <br>
>**~55 mins** <br><br>
>The enclosure and PCB price is only a guess for now since I have not designed it yet. I will update it after designing. Researched material for the enclosure and correct settings for PCB manufacturing for a PiCam2W so I can take care while designing.
>
><img src="Assets/Journal-Images/Screenshot-2026-12-12-153321.png" alt="Joural Entry 8a" width="500">
>
---
>**26 November 2026** <br>
>**Journal 9** <br>
>**~1 hr 25 mins**
>- Planned the pins before touching KiCad.
>- Display uses SPI0: MOSI, SCLK, CE0 plus three GPIOs for RST (17), DC (25) and BUSY (24).
>- Shutter button on GPIO18 with the internal pull-up, so no external resistor needed.
>- LBO from the PowerBoost on GPIO22.
>- Camera goes through its own ribbon so it uses no GPIO at all.
>- Made a small table of all this so I do not have to keep searching the pinout again.
>
><img src="Assets/Journal-Images/Screenshot-2026-12-12-155110.png" alt="Joural Entry 9a" width="500">
>
---
>**26 November 2026** <br>
>**Journal 10** <br>
>**~1 hr 40 mins** <br><br>
>Started the schematic in KiCad. Made the project, set up the sheet and placed the 2x20 header symbol for the Pi Zero. There are no ready symbols for the Waveshare display or the PowerBoost, so I used plain pin header symbols and named every pin properly so they are not confusing later. Watched a couple of tutorials again to remember how labels work.
>
><img src="Assets/Journal-Images/Screenshot-2026-12-12-162554.png" alt="Joural Entry 10a" width="500">
>
---
>**26 November 2026** <br>
>**Journal 11** <br>
>**~1 hr 15 mins** <br><br>
>Wired the display connector and the shutter button in the schematic using net labels. Kept the labels the same as the pin table from prior so I can check against it later.
>
><img src="Assets/Journal-Images/Screenshot-2026-12-12-162653.png" alt="Joural Entry 11a" width="500">
>
---
>**27 November 2026** <br>
>**Journal 12** <br>
>**~1 hr** <br><br>
>Power section of the schematic. Added the PowerBoost header, the slide switch, the battery connector, the 220uF capacitor near the 5V output and the two 0.1uF decoupling capacitors. 5V and GND go to the Pi through the header pins. Made a mistake and used the wrong header pins for 5V the first time; fixed it after checking the pinout again.
>
><img src="Assets/Journal-Images/Screenshot-2026-12-12-162910.png" alt="Joural Entry 12a" width="500">
>
---
>**27 November 2026** <br>
>**Journal 13** <br>
>**~2 hrs**
>- Footprint day. KiCad does not have footprints for half of my stuff.
>- Made a custom footprint for the PowerBoost pins using the dimension drawing from Adafruit.
>- Printed the footprint 1:1 on paper and held the real dimensions next to it, the first try was a bit off. Redid it.
>- Chose the footprints for the 12mm button and the slide switch by going through their datasheets.
>- Display connector is just an 8-pin 2.54 mm row since the module comes with a cable.
>
><img src="Assets/Journal-Images/Screenshot-2026-12-12-163237.png" alt="Joural Entry 13a" width="500">
>
><img src="Assets/Journal-Images/Screenshot-2026-12-12-163246.png" alt="Joural Entry 13b" width="500">
>
---
>**27 November 2026** <br>
>**Journal 14** <br>
>**~1 hr 25 mins** <br><br>
>Ran ERC and got a lot of red marks. Power pins "not driven" (fixed with PWR_FLAG), pins I did not use (marked with no connect flags) and one label which was named DC on one side and D_C on the other. It took some time to find that last one. Zero errors at the end.
>
><img src="Assets/Journal-Images/Screenshot-2026-12-12-164138.png" alt="Joural Entry 14a" width="500">
>
---
>**28 November 2026** <br>
>**Journal 15** <br>
>**~3 hrs 30 mins** <br><br>
>Opened the PCB editor, imported the footprints and tried to decide the board outline and placement. This took an eternity. The board has to carry the Pi on its header, the PowerBoost, the battery connector, the display connector, the button and the switch, and all of it needs to line up with the display size and the future enclosure. Did two versions of the outline. The first one was too wide, so I moved the PowerBoost and the switch and shrank it. Finally happy with the layout.
>
><img src="Assets/Journal-Images/Screenshot-2026-12-12-164301.png" alt="Joural Entry 15a" width="500">
>
---
>**28 November 2026** <br>
>**Journal 16** <br>
>**~1 hr 20 mins** <br><br>
>Started routing with the power nets first. Made the 5V track wider than the signal ones since the whole camera runs through it, and kept it short and direct between the PowerBoost and the header.
---
>**28 November 2026** <br>
>**Journal 17** <br>
>**~1 hr 35 mins** <br><br>
>Routed the SPI and control lines going to the display. Kept them on the front as much as I could and used the back only where I had to jump over something. A couple of times I had to rip up a track and place the connector a bit differently, since a clean route is more fun than a quick one.
>
---
>**29 November 2026** <br>
>**Journal 18** <br>
>**~1 hr 30 mins** <br><br>
>Finished the last few routes (button and LBO). Then added ground fill zones on both layers and a few stitching vias to tie the two sides together. Checked that no islands of copper were left floating. Feels like very clean routing done.
>
><img src="Assets/Journal-Images/Screenshot-2026-12-12-164534.png" alt="Joural Entry 18a" width="500">
>
---
>**29 November 2026** <br>
>**Journal 19** <br>
>**~1 hr 10 mins**
>- Ran DRC for the first time. It was not happy.
>- Track too close to the header pads, fixed by moving it a bit.
>- A track running too near to the board edge, pulled it inward.
>- Silkscreen text sitting on top of pads, moved all of them.
>- Zero DRC errors after a few rounds.
>
><img src="Assets/Journal-Images/Screenshot-2026-12-12-164652.png" alt="Joural Entry 19a" width="500">
>
---
>**29 November 2026** <br>
>**Journal 20** <br>
>**~1 hr 25 mins** <br><br>
>Silkscreen time. Added the PiCam2W name and a version number, labelled the button and the slide switch, marked battery polarity with + and - and added small labels near the connectors so future me knows what goes where. Wanted to add a drawing too but it did not look clean at that size, so I kept it text only. Also, added some QR codes for some songs basically so that the PCB mask does not seem very empty.
>
><img src="Assets/Journal-Images/Screenshot-2026-12-12-165005.png" alt="Joural Entry 20a" width="500">
>
---
>**30 November 2026** <br>
>**Journal 21** <br>
>**~1 hr 15 mins** <br><br>
>Before ordering anything, I went through the whole schematic again with the pinout and the display datasheet open side by side. Found a real mistake: RST and BUSY were swapped on the display connector. The board would have never refreshed the screen. Fixed the schematic and updated the netlist.
---
>**30 November 2026** <br>
>**Journal 22** <br>
>**~1 hr** <br><br>
>Rerouted the two display lines after the swap. It broke a nearby track, so I had to redo a small area around the connector. Ran DRC again, clean.
---
>**30 November 2026** <br>
>**Journal 23** <br>
>**~1 hr 40 mins** <br><br>
>Went looking for 3D models. Almost all of them were found on GRAB CAD and a few on Sketchfab. Saved all of them as .step files in the project folder as well as attached them to the footprint of components. Some were found by default in KiCAD. Took very long cause I had to manually place everything on the board with very minute changes in x-y-z positions.
>
><img src="Assets/Journal-Images/Screenshot-2026-12-12-165525.png" alt="Joural Entry 23a" width="500">
>
><img src="Assets/Journal-Images/Screenshot-2026-12-12-165548.png" alt="Joural Entry 23b" width="500">
>
><img src="Assets/Journal-Images/Screenshot-2026-12-12-165611.png" alt="Joural Entry 23c" width="500">
>
><img src="Assets/Journal-Images/Screenshot-2026-12-12-165639.png" alt="Joural Entry 23d" width="500">
>
><img src="Assets/Journal-Images/Screenshot-2026-12-12-165655.png" alt="Joural Entry 23e" width="500">
>
><img src="Assets/Journal-Images/Screenshot-2026-12-12-165720.png" alt="Joural Entry 23f" width="500">
>
><img src="Assets/Journal-Images/Screenshot-2026-12-12-165744.png" alt="Joural Entry 23g" width="500">
>
---
>**1 December 2026** <br>
>**Journal 24** <br>
>**~1 hr 5 mins** <br><br>
>Attached the 3D models to the footprints and fixed their offsets and appearances. Alt+3 for the first full look at the PCB.
>
><img src="Assets/Screenshot-2026-12-12-113856.png" alt="Joural Entry 24a" width="500">
>
---
>**1 December 2026** <br>
>**Journal 25** <br>
>**~1 hr 15 mins** <br><br>
>Exported the fabrication files with the Fabrication Toolkit plugin. Opened the gerbers in a viewer to check that every layer looked right, and uploaded them to JLCPCB for a proper quote. Chose 2 layers, FR4, 1.6mm, HASL with lead and untented vias. 5 boards come to around $10.
>
><img src="Assets/Journal-Images/Screenshot-2026-12-12-170201.png" alt="Joural Entry 25a" width="250">
>
---
>**1 December 2026** <br>
>**Journal 26** <br>
>**~1 hr** <br><br>
>Planned the firmware before writing a line. Drew a small flow: start the display, start the camera, then loop and wait for the button. On press, take a photo, save it and show it on the screen. Decided on Python with Picamera2, gpiozero and Pillow, plus the Waveshare driver for the screen. A small Flask page will let me view the photos from my phone.
---
>**2 December 2026** <br>
>**Journal 27** <br>
>**~1 hr 25 mins** <br><br>
>Started camera_main.py. Set up Picamera2 with a still configuration at the full sensor size and added a short wait after starting so the exposure can settle before the first photo. Photos are named with the date and time. Added a counter at the end of the name in case two photos land in the same second.
---
>**2 December 2026** <br>
>**Journal 28** <br>
>**~1 hr 30 mins** <br><br>
>Display part of the firmware. Read through the Waveshare driver code to understand init, display and sleep. Wrote a function that draws a centered title and a smaller line under it, for messages like Ready, Low battery or Error. Kept the driver name in a constant at the top so I can change the display later without rewriting everything. The display goes to sleep after every update so it does not stay powered.
---
>**2 December 2026** <br>
>**Journal 29** <br>
>**~1 hr 35 mins** <br><br>
>Wrote the part that shows the photo on the e-paper. A 12 MP JPEG is heavy for the Pi Zero, so I load it in at a reduced size first, fit it to 400 x 300, boost the contrast and then convert it to 1 bit. Tried the same steps on my laptop with some sample photos to see how the dots look. Contrast boost worked quite.
---
>**3 December 2026** <br>
>**Journal 30** <br>
>**~1 hr 25 mins** <br><br>
>Button handling. Added a short delay and a second check to ignore noise, then wait until the button is released so holding it does not take 50 photos. Then found a problem while reading the Waveshare config: its driver uses GPIO18 as a power pin, which is the same pin my button is on. I do not want to change the PCB for that, so I will move the driver pin to another one (GPIO27) in the install script later.
---
>**3 December 2026** <br>
>**Journal 31** <br>
>**~1 hr 15 mins**
>- Added the low battery check by reading the LBO pin every 5 seconds.
>- The first version showed the warning on a single low reading, but the battery voltage can dip for a moment when the camera starts. So now it needs 3 low readings in a row.
>- Added a free space check so the camera shows a message instead of crashing when the SD card is nearly full.
---
>**3 December 2026** <br>
>**Journal 32** <br>
>**~1 hr** <br><br>
>Wrote log_setup.py. A log file that grows forever won't be great for storing manners, so I made a small handler that trims the file to the last 1 MB when it reaches 5 MB. The camera and the web page both use it, so everything ends up in one log which is easy to read when something goes wrong.
---
>**4 December 2026** <br>
>**Journal 33** <br>
>**~1 hr 25 mins** <br><br>
>Made the camera behave like a real device. Handled the stop signals so it shows "Shut down" on the screen and closes the camera and pins properly. If something unexpected happens, it shows an error screen instead of staying blank. Wrote two systemd service files, one for the camera and one for the web page, so both start by themselves on boot.
---
>**4 December 2026** <br>
>**Journal 34** <br>
>**~2 hrs 10 mins** <br><br>
>Started web_server.py with Flask. It lists all the photos in a grid, and lets me download or delete them. Only file names that match the camera's naming pattern are allowed, so nobody can request a random file from the Pi. Ran it on my laptop with a folder of dummy photos by changing the paths for a while, and the page is fine.
---
>**4 December 2026** <br>
>**Journal 35** <br>
>**~1 hr 10 mins** <br><br>
>The grid loaded the full photos, which would be painfully slow on a Zero 2W. Added small thumbnail and preview copies that are made once and saved in a cache folder. Another thing I fixed was two requests making the same thumbnail at the same time and ending up with a half-written file. Now each one writes to its own temp file and then replaces the real one.
---
>**5 December 2026** <br>
>**Journal 36** <br>
>**~1 hr 45 mins** <br><br>
>Added a password system for the web page. The password is stored as a salted PBKDF2 hash and never as plain text, and the secret key for the login session is generated once and kept in a file only the user can read. Deleting one photo is easy, but deleting several at once asks for the password. Wrong passwords wait one second before replying so guessing is slow.
---
>**5 December 2026** <br>
>**Journal 37** <br>
>**~2 hrs** <br><br>
>Worked on how the page looks and feels. Added a photo viewer with previous and next buttons, a select all box, downloading many photos as a zip and a theme button (auto, light, dark). Also added a page to view the log from the browser so I do not need SSH just to read it.
---
>**5 December 2026** <br>
>**Journal 38** <br>
>**~2 hrs 30 mins**
>- Wrote install_picam2w.sh so that anyone can set up the camera with one command.
>- It installs the packages, downloads only the Waveshare driver folder from their repository and turns on SPI.
>- This is where the GPIO18 fix lives. A sed line changes the driver's power pin to GPIO27.
>- Newer Raspberry Pi OS keeps config.txt in /boot/firmware and older ones in /boot, so I made a small function that finds the right one.
>- Also added a fallback in case RPi.GPIO is missing and a check at the end to see if every module imports properly.
>- The display module only loads after SPI is on, so the script asks for a reboot at the end.
---
>**6 December 2026** <br>
>**Journal 39** <br>
>**~1 hr 10 mins** <br><br>
>Planned the enclosure first. Imported the pcb .step file into Onshape to get a better reference while making the enclosure. Decided where the lens, the button, the slide switch and the charging port will be, and put the lanyard holes in the corners.
>
><img src="Assets/Journal-Images/Screenshot-2026-12-12-171339.png" alt="Joural Entry 39a" width="500">
>
---
>**6 December 2026** <br>
>**Journal 40** <br>
>**~3 hrs 30 mins** <br><br>
>Opened Onshape and imported the PCB .step file so I can build around the real board. Made the bottom shell: outer walls, a pocket for the batteries and the posts where the PCB will sit. Many sketches had to be fixed since I kept getting over-defined constraints. Boring but needed.
>
><img src="Assets/Journal-Images/Screenshot-2026-12-12-171637.png" alt="Joural Entry 40a" width="500">
>
---
>**6 December 2026** <br>
>**Journal 41** <br>
>**~1 hr 40 mins** <br><br>
>Started the top shell. Made the same outer shape as the bottom, then cut the display window so the e-paper screen shows through. Added a small lip around the edge so the two halves sit together properly.
>
><img src="Assets/Journal-Images/Screenshot-2026-12-12-171701.png" alt="Joural Entry 41a" width="500">
>
---
>**7 December 2026** <br>
>**Journal 42** <br>
>**~1 hr 20 mins** <br><br>
>Cut the lens hole, the shutter button hole and the slide switch opening. Lined each one up with the real positions on the PCB model, so the button actually sits under its hole and not next to it.
>
><img src="Assets/Journal-Images/Screenshot-2026-12-12-171756.png" alt="Joural Entry 42a" width="500">
>
><img src="Assets/Screenshot-2026-12-12-115409.png" alt="Joural Entry 42b" width="500">
>
---
>**7 December 2026** <br>
>**Journal 43** <br>
>**~1 hr 35 mins** <br><br>
>Designed the PCB supports as a separate part so they can be printed on their own. Added the screw holes for the M2.5 and M2 screws for the Pi, the camera and the board. Checked the screw lengths in the BOM against the real thickness of the parts.
>
><img src="Assets/Journal-Images/Screenshot-2026-12-12-171846.png" alt="Joural Entry 43a" width="500">
>
---
>**7 December 2026** <br>
>**Journal 44** <br>
>**~1 hr 25 mins** <br><br>
>Added the small details. Hollows in the corner for the lanyard, an opening on the side for the USB charging port and a clean space around the slide switch. The lanyard hole had to be moved twice because it was too close to the wall. As well as defining a new plane for the port cut sketch so that deleting the reference pcb .step import does not give a missing entity error.
>
><img src="Assets/Journal-Images/Screenshot-2026-12-12-171923.png" alt="Joural Entry 44a" width="500">
>
---
>**7 December 2026** <br>
>**Journal 45** <br>
>**~1 hr 40 mins** <br><br>
>Found a fit problem. The display module's driver board sticks out more than I thought and it hit the top shell. I had to make the pocket deeper, which changed the wall height(extrusion) and meant redoing a part of the bottom shell too. Rechecked with the models and now the clearance is fine.
>
><img src="Assets/Journal-Images/Screenshot-2026-12-12-172202.png" alt="Joural Entry 45a" width="500">
>
---
>**8 December 2026** <br>
>**Journal 46** <br>
>**~2 hrs 20 mins** <br><br>
>Made one big assembly with everything: PCB, Pi, display, camera, batteries, top and bottom shells and the supports. Mated the parts and checked for interference. Fixed two small overlaps. This is the overall design file which I will keep in the Collective folder. I had to get the 3d models of the Pi Cam Module 3 and the battery from GrabCAD along with some additional ones.
>
><img src="Assets/Journal-Images/Screenshot-2026-12-12-172259.png" alt="Joural Entry 46a" width="500">
>
><img src="Assets/Journal-Images/Screenshot-2026-12-12-172546.png" alt="Joural Entry 46b" width="500">
>
><img src="Assets/Journal-Images/Screenshot-2026-12-12-172622.png" alt="Joural Entry 46c" width="500">
>
---
>**8 December 2026** <br>
>**Journal 47** <br>
>**~1 hr 5 mins** <br><br>
>Exported the .step files for the top, the bottom and the PCB supports. Wrote the print specs (0.2mm, PLA, 30% infill) and checked the print quote again from Robu for the real weight, around 100 gm. Updated the BOM with the new price. Orange and white PLA is the plan.
>
><img src="Assets/Journal-Images/Screenshot-2026-12-12-173704.png" alt="Joural Entry 47a" width="500">
>
---
>**9 December 2026** <br>
>**Journal 48** <br>
>**~1 hr 30 mins** <br><br>
>Designed a few stickers for the enclosure in Canva and saved the files in the Art folder. Fitted them to the actual flat areas of the shell so they do not hang over the edges or cover the holes.
>
><img src="Assets/Journal-Images/Screenshot-2026-12-12-173750.png" alt="Joural Entry 48a" width="500">
>
---
>**9 December 2026** <br>
>**Journal 49** <br>
>**~1 hr** <br><br>
>I didn't know a perfect way of sticking the stickers on the overall model of PiCam2W, so I just made a panel with a very tiny extrusion and added the images on it as a decal in Onshape. Though it's just for viewing cause exporting the model does not preserve the sticker decals.
>
><img src="Assets/Journal-Images/Screenshot-2026-12-12-174041.png" alt="Joural Entry 49a" width="500">
>
---
>**9 December 2026** <br>
>**Journal 50** <br>
>**~1 hr 15 mins** <br><br>
>Installed the pcb2blender plugin, exported the .pcb3d file and imported it into Blender. The board came in with all the colors and parts on it. Spent the rest of the time setting up a clean background and a camera.
>
><img src="Assets/Journal-Images/Screenshot-2026-12-12-174229.png" alt="Joural Entry 50a" width="500">
>
---
>**10 December 2026** <br>
>**Journal 51** <br>
>**~2 hrs 10 mins** <br><br>
>Rendered the front and back of the PCB in Blender. Fiddled with lights, the board color and the camera angle. Rendering took long on my laptop, so I lowered the sample count and used denoise instead of waiting forever. Being a beginner in Blender, I didn't know the controls were out, and I didn't even understand the settings, which ultimately made it very difficult for me to render those 4 images. Eventually, Worth it. Huge thanks to my friend @oru for helping me with the renderings <3
>
><img src="Assets/Journal-Images/Screenshot-2026-12-12-174659.png" alt="Joural Entry 51a" width="500">
>
><img src="Assets/Journal-Images/Screenshot-2026-12-12-174753.png" alt="Joural Entry 51b" width="500">
>
><img src="Assets/PiCam2W_PCB_Render_Back.png" alt="Joural Entry 51c" width="500">
>
><img src="Assets/PiCam2W_PCB_Render_Front.png" alt="Joural Entry 51d" width="500">
>
---
>**10 December 2026** <br>
>**Journal 52** <br>
>**~3 hrs 10 mins** <br><br>
>Rendered the whole camera. Exported the enclosure from Onshape as a .step, put it in Blender with the PCB and the display. I had to use a .step importer extension as Blender doesn't natively support it. Needed a lot of trial and error with the lighting so the white did not blow out. The front and the back renders came out great.
>
><img src="Assets/PiCam2W_Overall_Render_Back.png" alt="Joural Entry 52a" width="500">
>
><img src="Assets/PiCam2W_Overall_Render_Front.png" alt="Joural Entry 52b" width="500">
>
---
>**11 December 2026** <br>
>**Journal 53** <br>
>**~1 hr 20 mins** <br><br>
>Final pass on the BOM. Opened every link again, checked the prices and the quantities and fixed a couple that changed. Added shipping and taxes ($22) and made the total ($287). Exported BOM.csv and made the table for the README as well using a web-based tool tableconvert.
>
><img src="Assets/Journal-Images/Screenshot-2026-12-12-175130.png" alt="Joural Entry 53a" width="500">
>
---
>**11 December 2026** <br>
>**Journal 54** <br>
>**~1 hr 10 mins** <br><br>
>Cleaned up the repository. Made the folders Art/, Assets/, Firmware/, Hardware/CAD/Collective, Hardware/CAD/Enclosure, Hardware/PCB/3D-Models and Hardware/PCB/Fabrication. Zipped the firmware files together with the install script, added the MIT license and pushed everything. Turned out to be a very clean and organized repository.
>
><img src="Assets/Journal-Images/Screenshot-2026-12-12-175412.png" alt="Joural Entry 54a" width="150">
>
---
>**12 December 2026** <br>
>**Journal 55** <br>
>**~1 hr 45 mins** <br><br>
>Wrote the README. Retook the KiCad and Onshape screenshots, added the renders, wrote the repository structure and the steps to make PiCam2W, including the firmware setup from flashing the SD card to the final reboot. Added the fabrication specs and the BOM table, and the Onshape links. Read it once from the top as if I was a stranger, and fixed a few unclear lines. Near the end of the project, this turned out to be a very polished pocket camera.
---
>**Summary:**<br>
>Worked about 85 hrs over three weeks. Loved the process: sketching, searching for parts, the BOM and fabrication quotes, schematic, PCB, firmware, enclosure, stickers, renders and README. Outcome: a pocket camera ready to be fabricated and built:p
