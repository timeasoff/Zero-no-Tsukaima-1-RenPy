# P0 visual order, first pass, 2026-12-26

## ERROR / FIXED

* Source 07 scene 344 lines 8–46. Stage 88 and track 5 precede three thoughts. Stop over 1000 ms, then 2/1145/1166/1145/2, then 41 and track 19. The port opened with the card and skipped the stop. Moved the localized card after the thoughts and restored the white transitions. Retained the existing overlay helper and call site ID. Its internal dissolves and padding approximate the PS2 lettering transition. Exact timing remains open.
* Source 90 scenes 1582 L1444 and 1694 L3995. The port held 165 and 176 through the next voice. Restored 167 and 177 after the unvoiced lines using the 1000 ms imageTime. Scene 1639 L2752 switched from 119 to 171 after the thought and SE 57. Restored the 1000 ms crossfade.
* Source 91 scene 1770 L1574. The port retained the night sky instead of event 185. Scenes 1841 L3073, 1842 L3097, 1843 L3122, 1849 L3228, 1851 L3309, 1858 L3508 and 1859 L3552 retained 193 or 196 instead of 214. Restored each 1000 ms crossfade after the thought, before the next dialogue (unvoiced in 1842).

## Evidence and limits

Chapter 6 and extra pipelines returned 0 with warnings. SDK compile passed. qa_intro_six passed 4 assertions. Reviewed 52 samples at about 5 Hz, sky to white to card to white to room, no persistent empty box. Set ZNT_SHOTS to a fresh absolute folder then run the test and python tools/qa_contact_sheet.py FOLDER six_ (ImageMagick). qa_extra_cg_order passed 11 state checks at target dialogue. These jumps do not verify entry routes, intermediate frames in extras or save/load.

Run python tools/qa_stage_windows.py to refresh stage_windows.csv. Source numbers 01–29, 90, 91. Of 3356 stage/event image assignments, 805 have matching name sequences in a single port window, 53 need review and 2498 have no unique bounded window. Counts are assignments, not scenes. CANDIDATE / ??? for all review and unanchored rows. Review source 03 scenes 81, 82, 106, 125, 130, 1043, 1049 and source 12 scenes 1179, 1901, 1903, 1910 next. Check stage visibility behind event layers before changing backgrounds.

Voice pairs can repeat in the source. Equality does not prove a route, timing, layer visibility or dialogue placement. Only literal fade/flash/dissolve targets between voices are compared. The export does not detect all extra port cues, trace jumps or cover sprites, audio, shake or pauses.
