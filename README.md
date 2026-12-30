# Awesome SparkX i7 [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> Tools, models, guides and fixes for the Creality SPARKX i7 3D printer.

The SPARKX i7 is an affordable multicolor printer that runs Klipper behind the screen of Creality. That makes it easy to extend, but what people have made for it is scattered over GitHub, MakerWorld, Creality Cloud and forums, in ten languages. This list brings it together.

*Tried on the i7* means that the author says so. The entries with a ¹ are made by the maintainer of this list.

**Do you know something that is missing, or does something no longer work?** [Tell us](https://github.com/tiadiff/awesome-sparkx-i7/issues/new/choose), or [change the list](contributing.md).

## Contents

- [The printer in short](#the-printer-in-short)
- [Official guides](#official-guides)
- [When something goes wrong](#when-something-goes-wrong)
- [Slicers and profiles](#slicers-and-profiles)
- [Projects made for other printers](#projects-made-for-other-printers)
- [Monitoring and control](#monitoring-and-control)
- [Smart home](#smart-home)
- [Filament and CFS](#filament-and-cfs)
- [Print costs](#print-costs)
- [Things to print](#things-to-print)
- [CAD and hardware files](#cad-and-hardware-files)
- [Drawing and music](#drawing-and-music)
- [AI](#ai)
- [Under the hood](#under-the-hood)
- [Reviews](#reviews)
- [Community](#community)
- [SPARKX i8](#sparkx-i8)

## The printer in short

| | |
| --- | --- |
| **Build volume** | 260 × 260 × 255 mm |
| **Hotends** | 0.4 mm, hardened steel. Also 0.2, 0.6 and 0.8 mm, changed without tools |
| **Temperatures** | Up to 300 °C for the nozzle and 100 °C for the bed |
| **Colors** | Four, with one CFS Lite or one CFS Nano |
| **Fluidd** | `http://<address of the printer>:4408` in a browser, with the bed mesh and the console |
| **For programs** | Moonraker on port 7125, the WebSocket of Creality on 9999, the camera (WebRTC) on 8000 |
| **Root access** | In the settings on the touchscreen. Off by default since firmware 1.1.2.4, and without it there is no SSH |

## Official guides

- [User guide](https://wiki.creality.com/en/sparkx/i7) - Setup, calibration, maintenance, and how to replace almost every part, with pictures.
- [FAQ](https://wiki.creality.com/en/sparkx/i7/faq) - Materials, nozzles, plates, space on the desk, and which CFS works with it.
- [Firmware history](https://wiki.creality.com/en/sparkx/i7/firmware-updates) - What has changed in every version.
- [Downloads](https://www.creality.com/download/sparkx-i7) - Creality Print, firmware and manuals.
- [Videos](https://www.creality.com/video/sparkx-i7) - Unboxing, setup and tutorials.
- [CFS Lite guide](https://wiki.creality.com/en/sparkx/cfs-lite) - The four-color unit that stands beside the printer.
- [CFS Nano guide](https://wiki.creality.com/en/cfs-nano) - The four-color unit on top of the printer. It needs firmware 1.1.5.4 or later.
- [CFS Mini guide](https://wiki.creality.com/en/cfs-mini) - One color at a time, with automatic change to the next spool.
- [TPU guide](https://wiki.creality.com/en/sparkx/i7/print-tpu) - How to print flexible filaments.

## When something goes wrong

- [Error codes](https://wiki.creality.com/en/sparkx/error-code) - What the codes on the screen mean.
- [Known issues and fixes](https://printer-hub.com/posts/creality-sparkx-i7-known-issues) - Seventeen problems reported by owners, with the causes and the firmware that solves them.
- [Clogs and under-extrusion](https://wiki.creality.com/en/sparkx/i7/clogged-nozzle) - Official guide, from the easiest check to the hardest.
- [Layer shifting](https://wiki.creality.com/en/sparkx/i7/layer-shifting-issue) - Official guide.
- [Plastic around the hotend](https://wiki.creality.com/en/sparkx/i7/hotend-clumping) - Official guide to clean it without damage.
- [Belt tension](https://wiki.creality.com/en/sparkx/i7/belt-tensioning) and [lubrication](https://wiki.creality.com/en/sparkx/i7/motion-mechanism-lubrication) - The maintenance that the printer does not do by itself.
- [Plate scratched with OrcaSlicer](https://github.com/OrcaSlicer/OrcaSlicer/issues/15201) - The start G-code of its i7 profiles can drag the nozzle over the plate after the purge line. Read it before your first print with OrcaSlicer.
- [Creality Print optimizer](https://github.com/tiadiff/Creality-SparkX-Optimizer)¹ - Fixes slow startup, freezes while slicing for the i7 and windows that are cut off. For Windows, and it can put everything back.

## Slicers and profiles

- [Creality Print](https://github.com/CrealityOfficial/CrealityPrint) - The slicer of Creality and its source code, with profiles for all four hotends.
- [OrcaSlicer](https://github.com/OrcaSlicer/OrcaSlicer) - Has profiles for the i7 since version 2.4.0, and reads which filaments are in the CFS Lite. Mind the [scratched plate](https://github.com/OrcaSlicer/OrcaSlicer/issues/15201).
- [PancakeSlicer](https://github.com/ZimengXiong/PancakeSlicer) - Slicer in the browser for your own server, with the engine and the i7 profiles of OrcaSlicer.
- [Polymaker presets](https://github.com/Polymaker3D/Polymaker-Preset) - Settings by the manufacturer for its filaments, with files for the i7 and Creality Print.
- [AccessSlice](https://github.com/Accessible3D-Edis/AccessSlice) - For people who are blind or have low vision. Works with a screen reader from start to finish.
- [Invora Print Studio](https://github.com/devbaoo/invora-print-studio) - Cuts a model into parts with pins and holes, and makes presets for Creality Print. For Windows, in Vietnamese, with instructions in English.
- [AL3Dprint](https://github.com/schule-al/AL3Dprint) - CAD and slicer for schools in a single HTML file. In German, not tried on the printers yet.

## Projects made for other printers

- [Amby MakerWorld Converter](https://github.com/ohthanasak/makerworld-converter) - Browser extension that turns the print profiles of MakerWorld into projects for Creality Print. Tried on the i7.
- [MakerWorld to Creality](https://github.com/Dilermas/makerworld-to-creality-sparkx-i7) - Chrome extension with the same aim, for the i7 and the K2 family. Instructions in Portuguese.
- [PlateShift](https://github.com/viceroy172/PlateShift) - Converts projects of Bambu Studio, PrusaSlicer and Creality Cloud on your computer, without the internet. For Windows, macOS and Linux.

## Monitoring and control

- [CronoPrint](https://github.com/tiadiff/Creality-SparkX-CronoPrint)¹ - Live status, camera, history, costs, spools and maintenance on Windows. Tried on the i7, in Italian.
- [Tray widget](https://github.com/tiadiff/creality-sparkx-widgety)¹ - Progress, time left, temperatures and CFS colors beside the clock of Windows. Tried on the i7.
- [Open Deck](https://github.com/mateomodar/Open-Deck) - Dashboard for all your printers on a 7-inch ESP32 touchscreen, without cloud. Tried on the i7.
- [Creality i7 dashboard](https://github.com/Carl0sFabian/creality-i7-dashboard) - Web page with 3D models of your printers, filament for each slot, history and totals. In Spanish, with a [demo](https://carl0sfabian.github.io/creality-i7-dashboard/).
- [Creality Panel](https://github.com/Atomik0/Creality-Panel) - One web page for several Klipper printers, with cameras, CFS and notifications. In Spanish.
- [SPARKX i7 Web UI](https://github.com/3khz913/sparkx-i7-ui) - Control panel with bed mesh, calibration, CFS, timelapse and detection of failed prints. In Arabic, with instructions in English.
- [SPARKX print timer](https://github.com/wwofq0/creality_sparkx_timer_gui) - Starts a print at the time you choose, with the CFS slots you choose. A test version, for Docker.
- [STRIARK Camera](https://github.com/PolakSS/striark-sparkx-i7-camera) - Live camera, light and timelapse gallery inside Fluidd and OrcaSlicer. Beta, tried on the i7, needs root access.
- [LayerShot](https://github.com/HackMan3D/Hackman3D-LayerShot) - Small ESP32 that makes a phone, a GoPro or a DJI camera take a picture at every layer.
- [SimplyPrint](https://simplyprint.io/setup-guide/creality/sparkx-i7/on-printer) - Cloud service to manage printers. Its guide also shows how to turn on root access, which it needs.

## Smart home

- [Home Assistant integration](https://github.com/jingjoks/ha-creality-sparkx) - Sensors, camera and controls over the local network. Tried on the i7, instructions in Thai.
- [ioBroker adapter](https://github.com/inventwo/ioBroker.creality) - Print status, CFS, fans, light, pause and stop. Tried on the i7.

## Filament and CFS

- [CFS Lite retract macro](https://github.com/radzki/Sparkx-i7) - Pulls the filament much further back than *Unload* does, with all the measurements. Tried on the i7.
- [ChromaSave](https://github.com/deathstroke-co/ChromaSave) - Plugin for OrcaSlicer that wastes less filament at every color change.
- [FilaMan driver](https://github.com/eduardoribeiro/filaman-creality-cfs) - Takes the filament that a print has used from the right spool in the FilaMan manager. Tried on the i7 with CFS Lite.
- [SpoolSwitch](https://github.com/homerjatmoes/spoolswitch) - Tells Spoolman which spool is in which slot by scanning two labels.
- [SparkTag-CFS](https://github.com/Nenomernoi/SparkTag-CFS) - Station with an Arduino that writes RFID tags for spools of any brand, and a program that adds those brands to the printer. Tried on the i7, needs root access.
- [TigerSpool](https://github.com/TigerTag-Project/TigerSpool-RFID) - Box with an ESP32 that reads the tag of a spool and writes material, color and temperatures into the slot of the printer.
- [SparkX CFS Planner](https://github.com/Buhita/3DColorsPlanner) - Plans the order of the colors to change between a print and the next. In Spanish, [in the browser](https://buhita.github.io/3DColorsPlanner/).
- [AceSparkx](https://github.com/sixled/AceSparkx) - Uses the Anycubic ACE Pro in place of the CFS. For experts, in Spanish.

## Print costs

- [Calculadora SPARKX i7](https://github.com/Carlitros0101/sparkx-calculadora-3d) - Cost of a print in Chilean pesos, [in the browser](https://carlitros0101.github.io/sparkx-calculadora-3d/). In Spanish.
- [G-Code CostMaster](https://github.com/giahuy692/gcode-pricing-sparkx) - Reads the G-code and gives a price, [in the browser](https://giahuy692.github.io/gcode-pricing-sparkx/). In Vietnamese.

CronoPrint, [above](#monitoring-and-control), calculates the cost of every print that the printer has made.

## Things to print

### Collections

- [Essential mods by Hackman3D](https://www.crealitycloud.com/collection/3d-model-collection-zTAKoD) - On Creality Cloud.
- [SparkX i7 by HackMan3D](https://makerworld.com/en/collections/23817613-creality-sparkx-i7) - More than twenty models on MakerWorld: bins, brackets, cable guides, covers and tools.
- [Tag *sparkxi7* on Printables](https://www.printables.com/tag/sparkxi7) - Everything that people have marked for this printer.
- [25 mods explained](https://printer-hub.com/posts/creality-sparkx-i7-best-mods) - Which ones are useful, which are not, and what cannot be done.
- [Mods tried on video](https://www.youtube.com/watch?v=OnbGlwVi8H4) - By 3DELWORLD, eight minutes.

### Purge waste

- [Poop bin and deflector](https://makerworld.com/en/models/2276231-sparkx-i7-poop-bin-and-matching-poop-deflector) - The deflector keeps the waste from flying away.
- [Slide-out collector](https://makerworld.com/en/models/2590275-sparkx-i7-slide-out-poop-collector) - The tray comes out like a drawer.
- [Purge collector with removable bin](https://www.crealitycloud.com/model-detail/sparkx-i7-purge-collector-removable-bin) - The same idea on Creality Cloud.
- [Narrow purge bucket](https://makerworld.com/en/models/2540246-creality-sparkx-i7-narrow-purge-bucket) - Only 10 cm wide, for a printer against a wall.
- [Hex waste bin](https://www.printables.com/model/1916700-creality-sparkx-i7-hex-waste-bin) - On Printables.

### CFS Lite and spools

- [CFS Lite holder](https://makerworld.com/en/models/2590334-sparkx-i7-cfs-lite-holder) - Puts the CFS Lite on top of the printer, with four M3 screws.
- [CFS Lite top mount V2](https://www.crealitycloud.com/model-detail/sparkx-i7-cfs-lite-top-mount-v2-final-version) - Another way to do it, also [on Printables](https://www.printables.com/model/1678949-sparkx-i7-cfs-lite-top-mount-v2-final-version).
- [CFS Lite top mount V3](https://www.crealitycloud.com/model-detail/top-mount-cfs-lite-for-sparkx-i7-with-spool-holder-mount) - With a place for the spool holder.
- [CFS Lite stand](https://www.crealitycloud.com/model-detail/sparkx-i7-cfs-lite-stand) - For those who keep it on the desk.

### Cables and tubes

- [Hotend cable guide](https://makerworld.com/en/models/2590479-sparkx-i7-cable-guide-hotend-cable-holder) - Keeps the cable of the toolhead from getting caught by the gantry, a known cause of layer shifts.
- [PTFE guide system](https://www.crealitycloud.com/model-detail/sparkx-i7-cfs-lite-ptfe-guide-system) - Keeps the four tubes of the CFS Lite in order.
- [Tube mast](https://github.com/direksethi/parametric-desk-prints/tree/main/i7-tube-mast) - Holds the tubes in an arc. Written in Python, so that every size can be changed.

### Light and stability

- [Hackman LED system](https://www.crealitycloud.com/model-detail/hackman-led-system-sparkx-i7) - LED strips on the frame, to see the plate and the first layer.
- [LED system by FYSETC](https://github.com/FYSETC/Sparkx-i7-Led-System) - A version of the previous one that is easier to mount and to wire.
- [Reinforced frame brackets](https://makerworld.com/en/models/2590515-sparkx-i7-reinforced-frame-brackets-stability) - Stiffen the frame, above all with a CFS Lite on top.
- [Bottom riser](https://thangs.com/designer/Darren%203d%20Print/3d-model/Creality%20SparkX%20i7%20D3P%20bottom%20riser-1549028) - Base with drawers, a chute for the waste and a channel for LEDs.

### Experiments

- [Hinged blade door](https://github.com/Sa3doonAlRa3doon/sparkx-i7-hinged-blade-door) - Blade that pushes the finished print off the plate, to print one after the other. Not tried on a printer yet.

## CAD and hardware files

- [SPARKX_I7](https://github.com/CrealityOfficial/SPARKX_I7) - Official STEP files of the whole printer, the cover of the toolhead, the hotend and the cutter, and the connectors of the boards.
- [SPARKX i7 and CFS Nano](https://github.com/tiadiff/SPARKX-i7-CFS-Nano-CAD-Files)¹ - Unofficial FreeCAD and STL models of the printer with and without the CFS Nano, to design accessories and to plan the desk.

## Drawing and music

- [SparkX i7 Pen Plotter](https://github.com/joninitaj/SparkX-i7-Pen-Plotter) - A cover with a pen in place of the front of the toolhead, and a page that turns SVG files into G-code. Tried on the i7.
- [Pen Plotter Studio](https://github.com/tiadiff/Creality-SparkX-PenPlotter)¹ - Windows program that draws SVG, DXF, photos and texts, and guides you step by step. In Italian, tried only with a simulated printer so far.
- [Melody Studio](https://github.com/tiadiff/Creality-PrintMelody)¹ - Your own sounds for the start and the end of a print, from a piano roll, a MIDI file or your voice. For Windows, needs root access.

## AI

- [Vision AI](https://github.com/tiadiff/Creality-Print-VisionAI)¹ - Add-on for Creality Print on Windows that pauses the print when it sees spaghetti, and makes the camera sharper. Tried on the i7.
- [PrintPilot](https://github.com/nickthelegend/printpilot) - Skill for Claude Code that checks a file, sends it to the right CFS slot and watches the first minutes. Tried on the i7.
- [Crease](https://github.com/plausibleventures/crease) - Designs parts from a description, checks them, slices them and prints them. For the Mac, tried on the i7.
- [Kiln](https://github.com/codeofaxel/Kiln) - MCP server that lets an AI agent design, check and print, with a profile for the i7.

## Under the hood

- [scribbler](https://github.com/destinal/scribbler) - Emulates the whole printer on a PC, with its real firmware. Good for trying macros and settings without risk for the plate.
- [Configuration files](https://github.com/DigitalSaviour/SparkXi7-Configurations) - The original `printer.cfg` and `gcode_macro.cfg` of the i7, and a modified version.

## Reviews

- [Tom's Hardware](https://www.tomshardware.com/3d-printing/creality-sparkx-i7-review) - January 2026, with measurements of the purge waste.
- [The Gadgeteer](https://the-gadgeteer.com/2026/01/06/sparkx-i7-color-combo-ai-review-when-3d-printing-stops-feeling-intimidating/) - January 2026.
- [Basic Tutorials](https://basic-tutorials.com/reviews/gadget-reviews/creality-sparkx-i7/) - March 2026.
- [PCMag](https://uk.pcmag.com/3d-printers/165507/creality-sparkx-i7) - June 2026.
- [1,000 hours with the i7](https://www.reddit.com/r/Creality/comments/1v5u42c/1000_hours_in_my_honest_thoughts_on_the_creality/) - By an owner, on Reddit.
- [Fabbaloo](https://www.fabbaloo.com/news/hands-on-with-the-creality-sparkx-i7-3d-printer-part-1) - October 2026, in three parts.

## Community

- [r/SparkXi7](https://www.reddit.com/r/SparkXi7/) - The subreddit of the printer, also used by Creality for news about the firmware.
- [Creality forum](https://forum.creality.com/c/sparkx-i7/135) - The section for the i7, with answers from Creality.
- [Mods thread](https://forum.creality.com/t/sparkx-i7-mods/49781) - What other owners have printed for theirs.

## SPARKX i8

- [i8 user guide](https://wiki.creality.com/en/sparkx/i8) - Official.
- [Seven colors on the i8](https://github.com/brettdanger/sparkx-i8-7c) - Klipper add-on that joins a CFS Nano to one of its four lanes, with presets for OrcaSlicer.
- [Side purge presets](https://github.com/Hands3DLab/sparkx-i8-side-purge) - For Creality Print.

## License

[![CC0](https://licensebuttons.net/p/zero/1.0/88x31.png)](LICENSE)

This list is in the public domain. It is made by the community and is not related to Creality. The linked projects have licenses of their own.
