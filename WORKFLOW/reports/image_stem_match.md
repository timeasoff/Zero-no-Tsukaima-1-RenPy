# Decimal-stem images vs named assets (pixel MAE)

* threshold: full-size MAE <= 5.0
* gap = second-best MAE - best MAE (small gap = ambiguous)
* stems on disk: 207; strong matches: 206; strong AND used in scripts: 156

## Strong matches used in scripts

| id | kind | stem | name | MAE | 2nd | gap | uses |
|---|---|---|---|---|---|---|---|
| 54 | bg | SCENEDAT.BIN_00000054.TM2_0000 | theatre_inside | 1.207 | cafe_entrance_evening (59.042) | 57.836 | 146 |
| 41 | bg | SCENEDAT.BIN_00000041.TM2_0000 | room_bed | 1.222 | room_bed_evening (11.261) | 10.039 | 143 |
| 43 | bg | SCENEDAT.BIN_00000043.TM2_0000 | room_bed_night | 1.073 | room_bed (20.292) | 19.219 | 123 |
| 35 | bg | SCENEDAT.BIN_00000035.TM2_0000 | royal_reception_room | 2.628 | royal_reception_room_evening (12.560) | 9.932 | 56 |
| 50 | bg | SCENEDAT.BIN_00000050.TM2_0000 | theatre_entrance | 2.143 | theatre_entrance_evening (40.202) | 38.059 | 51 |
| 190 | cg | SCENEDAT.BIN_00000190.TM2_0000 | s_l_lie | 1.574 | s_l_lie_2 (2.435) | 0.861 | 41 |
| 182 | cg | SCENEDAT.BIN_00000182.TM2_0000 | l_ear | 1.474 | l_ear_3 (1.536) | 0.062 | 39 |
| 70 | bg | SCENEDAT.BIN_00000070.TM2_0000 | royal_room_night | 1.817 | royal_room (25.665) | 23.848 | 32 |
| 52 | bg | SCENEDAT.BIN_00000052.TM2_0000 | theatre_entrance_night | 1.889 | town_square_night_blurred (41.112) | 39.223 | 27 |
| 62 | bg | SCENEDAT.BIN_00000062.TM2_0000 | royal_hallway | 1.988 | royal_hallway_evening (14.264) | 12.276 | 26 |
| 64 | bg | SCENEDAT.BIN_00000064.TM2_0000 | royal_hallway_night | 1.823 | royal_hallway (27.999) | 26.175 | 25 |
| 71 | bg | SCENEDAT.BIN_00000071.TM2_0000 | tower | 1.867 | tower_evening (41.148) | 39.281 | 23 |
| 42 | bg | SCENEDAT.BIN_00000042.TM2_0000 | room_bed_evening | 1.150 | room_bed (10.717) | 9.568 | 21 |
| 176 | cg | SCENEDAT.BIN_00000176.TM2_0000 | l_whip | 1.613 | l_whip_3 (2.304) | 0.691 | 21 |
| 178 | cg | SCENEDAT.BIN_00000178.TM2_0000 | l_whip_3 | 1.607 | l_whip (2.300) | 0.693 | 21 |
| 187 | cg | SCENEDAT.BIN_00000187.TM2_0000 | l_swimsuit | 1.380 | l_swimsuit_2 (2.384) | 1.004 | 20 |
| 191 | cg | SCENEDAT.BIN_00000191.TM2_0000 | s_l_lie_2 | 1.575 | s_l_lie (2.437) | 0.862 | 20 |
| 168 | cg | SCENEDAT.BIN_00000168.TM2_0000 | s_tied | 2.022 | s_tied_2 (2.828) | 0.806 | 19 |
| 202 | cg | SCENEDAT.BIN_00000202.TM2_0000 | l_read_2 | 1.633 | l_read_3 (5.883) | 4.250 | 19 |
| 188 | cg | SCENEDAT.BIN_00000188.TM2_0000 | l_swimsuit_2 | 1.401 | l_swimsuit (2.385) | 0.985 | 17 |
| 185 | cg | SCENEDAT.BIN_00000185.TM2_0000 | l_s_sleep | 1.690 | l_s_sleep_2 (10.857) | 9.167 | 16 |
| 192 | cg | SCENEDAT.BIN_00000192.TM2_0000 | s_l_lie_3 | 1.591 | s_l_lie (2.874) | 1.284 | 16 |
| 169 | cg | SCENEDAT.BIN_00000169.TM2_0000 | s_tied_2 | 2.020 | s_tied (2.843) | 0.823 | 15 |
| 53 | bg | SCENEDAT.BIN_00000053.TM2_0000 | theatre_inside_2 | 1.046 | town_evening (66.358) | 65.311 | 14 |
| 252 | cg | SCENEDAT.BIN_00000252.TM2_0000 | k_cute | 1.604 | k_cute_2 (2.667) | 1.063 | 13 |
| 177 | cg | SCENEDAT.BIN_00000177.TM2_0000 | l_whip_2 | 1.606 | l_whip_3 (2.240) | 0.634 | 12 |
| 170 | cg | SCENEDAT.BIN_00000170.TM2_0000 | l_door | 1.540 | ha_forest_open (41.301) | 39.761 | 11 |
| 174 | cg | SCENEDAT.BIN_00000174.TM2_0000 | s_dress_2 | 1.737 | s_dress_3 (2.377) | 0.640 | 11 |
| 203 | cg | SCENEDAT.BIN_00000203.TM2_0000 | l_read_3 | 1.621 | l_read_2 (5.876) | 4.256 | 11 |
| 256 | cg | SCENEDAT.BIN_00000256.TM2_0000 | h_w | 1.901 | s_dress (63.453) | 61.553 | 11 |
| 36 | bg | SCENEDAT.BIN_00000036.TM2_0000 | royal_reception_room_evening | 2.507 | royal_reception_room (12.117) | 9.610 | 10 |
| 163 | cg | SCENEDAT.BIN_00000163.TM2_0000 | l_stepon_s_3 | 1.334 | l_stepon_s_4 (1.428) | 0.094 | 10 |
| 193 | cg | SCENEDAT.BIN_00000193.TM2_0000 | l_s_stick | 1.265 | l_s_stick_3 (2.006) | 0.741 | 10 |
| 253 | cg | SCENEDAT.BIN_00000253.TM2_0000 | k_cute_2 | 1.591 | k_cute (2.671) | 1.081 | 10 |
| 137 | cg | SCENEDAT.BIN_00000137.TM2_0000 | ha_school | 2.282 | ha_school_2 (8.120) | 5.838 | 9 |
| 167 | cg | SCENEDAT.BIN_00000167.TM2_0000 | s_dog_3 | 1.777 | s_dog_2 (2.281) | 0.504 | 9 |
| 173 | cg | SCENEDAT.BIN_00000173.TM2_0000 | s_dress | 1.742 | s_dress_2 (13.607) | 11.865 | 9 |
| 207 | cg | SCENEDAT.BIN_00000207.TM2_0000 | h_l_audience_2 | 1.571 | h_l_audience (9.134) | 7.563 | 9 |
| 130 | cg | SCENEDAT.BIN_00000130.TM2_0000 | l_s_sylphid_2 | 1.980 | t_sick (51.328) | 49.349 | 8 |
| 135 | cg | SCENEDAT.BIN_00000135.TM2_0000 | h_palace | 1.822 | l_s_sleep_2 (61.560) | 59.737 | 8 |
| 183 | cg | SCENEDAT.BIN_00000183.TM2_0000 | l_ear_2 | 1.475 | l_ear (3.832) | 2.357 | 8 |
| 236 | cg | SCENEDAT.BIN_00000236.TM2_0000 | t_sylphid | 1.680 | t_sylphid_2 (6.859) | 5.179 | 8 |
| 296 | cg | SCENEDAT.BIN_00000296.TM2_0000 | h_seat_3 | 1.411 | h_seat (1.987) | 0.576 | 8 |
| 123 | cg | SCENEDAT.BIN_00000123.TM2_0000 | l_seat_4 | 1.088 | l_seat_2 (42.000) | 40.911 | 7 |
| 175 | cg | SCENEDAT.BIN_00000175.TM2_0000 | s_dress_3 | 1.744 | s_dress_2 (2.375) | 0.631 | 7 |
| 189 | cg | SCENEDAT.BIN_00000189.TM2_0000 | l_swimsuit_3 | 1.400 | l_swimsuit (2.485) | 1.084 | 7 |
| 224 | cg | SCENEDAT.BIN_00000224.TM2_0000 | si_amulet | 1.953 | si_amulet_2 (2.224) | 0.271 | 7 |
| 237 | cg | SCENEDAT.BIN_00000237.TM2_0000 | t_sylphid_2 | 1.686 | t_sylphid (6.854) | 5.168 | 7 |
| 259 | cg | SCENEDAT.BIN_00000259.TM2_0000 | s_h_lie | 1.721 | ready_to_blow_2 (58.453) | 56.732 | 7 |
| 294 | cg | SCENEDAT.BIN_00000294.TM2_0000 | h_seat | 1.430 | h_seat_3 (2.029) | 0.599 | 7 |
| 128 | cg | SCENEDAT.BIN_00000128.TM2_0000 | s_ha_lie_3 | 1.674 | s_ha_lie (2.438) | 0.764 | 6 |
| 139 | cg | SCENEDAT.BIN_00000139.TM2_0000 | cat_ak | 1.909 | zero (63.264) | 61.355 | 6 |
| 140 | cg | SCENEDAT.BIN_00000140.TM2_0000 | l_cast | 1.751 | l_cast_2 (9.009) | 7.259 | 6 |
| 141 | cg | SCENEDAT.BIN_00000141.TM2_0000 | l_cast_2 | 2.166 | l_cast (8.818) | 6.652 | 6 |
| 162 | cg | SCENEDAT.BIN_00000162.TM2_0000 | l_stepon_s_2 | 1.360 | l_stepon_s (1.438) | 0.078 | 6 |
| 166 | cg | SCENEDAT.BIN_00000166.TM2_0000 | s_dog_2 | 1.767 | s_dog (2.182) | 0.415 | 6 |
| 172 | cg | SCENEDAT.BIN_00000172.TM2_0000 | l_door_3 | 1.725 | l_door_2 (2.193) | 0.468 | 6 |
| 221 | cg | SCENEDAT.BIN_00000221.TM2_0000 | si_watch | 1.845 | si_watch_2 (2.562) | 0.717 | 6 |
| 274 | cg | SCENEDAT.BIN_00000274.TM2_0000 | ha_writing | 1.933 | ha_writing_2 (8.394) | 6.461 | 6 |
| 275 | cg | SCENEDAT.BIN_00000275.TM2_0000 | ha_writing_2 | 1.895 | ha_writing (8.376) | 6.481 | 6 |
| 159 | cg | SCENEDAT.BIN_00000159.TM2_0000 | zero | 1.873 | zero_2 (37.470) | 35.597 | 5 |
| 184 | cg | SCENEDAT.BIN_00000184.TM2_0000 | l_ear_3 | 1.471 | l_ear (1.545) | 0.074 | 5 |
| 204 | cg | SCENEDAT.BIN_00000204.TM2_0000 | l_dress_sit | 1.937 | l_dress_sit_2 (7.434) | 5.497 | 5 |
| 206 | cg | SCENEDAT.BIN_00000206.TM2_0000 | h_l_audience | 1.554 | h_l_audience_2 (9.157) | 7.602 | 5 |
| 219 | cg | SCENEDAT.BIN_00000219.TM2_0000 | si_knit | 2.017 | si_knit_2 (3.034) | 1.017 | 5 |
| 220 | cg | SCENEDAT.BIN_00000220.TM2_0000 | si_knit_2 | 2.037 | si_knit (3.025) | 0.989 | 5 |
| 227 | cg | SCENEDAT.BIN_00000227.TM2_0000 | si_zero | 1.973 | l_stepon_s_4 (56.925) | 54.952 | 5 |
| 240 | cg | SCENEDAT.BIN_00000240.TM2_0000 | t_sick | 1.940 | t_sick_2 (4.291) | 2.351 | 5 |
| 244 | cg | SCENEDAT.BIN_00000244.TM2_0000 | t_s_up | 1.553 | ha_forest (43.975) | 42.422 | 5 |
| 248 | cg | SCENEDAT.BIN_00000248.TM2_0000 | s_k_fight | 2.323 | h_moon (50.620) | 48.297 | 5 |
| 268 | cg | SCENEDAT.BIN_00000268.TM2_0000 | h_kiss_2 | 1.498 | h_kiss (24.961) | 23.463 | 5 |
| 284 | cg | SCENEDAT.BIN_00000284.TM2_0000 | si_sailor_2 | 1.553 | si_sailor (2.072) | 0.519 | 5 |
| 287 | cg | SCENEDAT.BIN_00000287.TM2_0000 | t_cook | 2.051 | t_cook_3 (10.431) | 8.380 | 5 |
| 288 | cg | SCENEDAT.BIN_00000288.TM2_0000 | t_cook_2 | 2.055 | t_cook_3 (2.254) | 0.199 | 5 |
| 295 | cg | SCENEDAT.BIN_00000295.TM2_0000 | h_seat_2 | 1.416 | h_seat_3 (2.194) | 0.778 | 5 |
| 102 | cg | SCENEDAT.BIN_00000102.TM2_0000 | ak_appear_evening | 1.457 | l_swimsuit_3 (63.416) | 61.959 | 4 |
| 138 | cg | SCENEDAT.BIN_00000138.TM2_0000 | ha_school_2 | 2.300 | ha_school (8.138) | 5.837 | 4 |
| 171 | cg | SCENEDAT.BIN_00000171.TM2_0000 | l_door_2 | 1.713 | l_door_3 (2.181) | 0.467 | 4 |
| 196 | cg | SCENEDAT.BIN_00000196.TM2_0000 | l_s_stick_4 | 1.244 | l_s_stick_2 (2.003) | 0.759 | 4 |
| 249 | cg | SCENEDAT.BIN_00000249.TM2_0000 | k_lie | 2.065 | l_s_sleep_2 (59.515) | 57.450 | 4 |
| 250 | cg | SCENEDAT.BIN_00000250.TM2_0000 | k_magic | 2.292 | ha_zero (61.059) | 58.767 | 4 |
| 293 | cg | SCENEDAT.BIN_00000293.TM2_0000 | h_kiss_3 | 1.431 | h_kiss_2 (58.271) | 56.839 | 4 |
| 37 | bg | SCENEDAT.BIN_00000037.TM2_0000 | royal_reception_room_night | 2.380 | royal_reception_room (28.320) | 25.940 | 3 |
| 63 | bg | SCENEDAT.BIN_00000063.TM2_0000 | royal_hallway_evening | 1.796 | royal_hallway (13.314) | 11.518 | 3 |
| 122 | cg | SCENEDAT.BIN_00000122.TM2_0000 | l_seat_3 | 1.804 | l_seat_2 (27.344) | 25.540 | 3 |
| 126 | cg | SCENEDAT.BIN_00000126.TM2_0000 | s_ha_lie | 1.639 | s_ha_lie_2 (2.185) | 0.546 | 3 |
| 127 | cg | SCENEDAT.BIN_00000127.TM2_0000 | s_ha_lie_2 | 1.635 | s_ha_lie (2.202) | 0.567 | 3 |
| 129 | cg | SCENEDAT.BIN_00000129.TM2_0000 | l_s_sylphid | 2.392 | ak_sky (50.190) | 47.798 | 3 |
| 131 | cg | SCENEDAT.BIN_00000131.TM2_0000 | cat | 1.561 | cat_2 (7.759) | 6.198 | 3 |
| 132 | cg | SCENEDAT.BIN_00000132.TM2_0000 | cat_2 | 1.553 | cat (7.759) | 6.206 | 3 |
| 201 | cg | SCENEDAT.BIN_00000201.TM2_0000 | l_read | 1.409 | l_read_2 (11.065) | 9.657 | 3 |
| 223 | cg | SCENEDAT.BIN_00000223.TM2_0000 | si_cook | 2.020 | l_dress_sit (63.481) | 61.461 | 3 |
| 270 | cg | SCENEDAT.BIN_00000270.TM2_0000 | ha_zero | 1.641 | zero_2 (52.595) | 50.954 | 3 |
| 271 | cg | SCENEDAT.BIN_00000271.TM2_0000 | ha_naked | 1.622 | h_seat (55.606) | 53.984 | 3 |
| 55 | bg | SCENEDAT.BIN_00000055.TM2_0000 | room_table | 0.933 | room_table_evening (11.783) | 10.849 | 2 |
| 57 | bg | SCENEDAT.BIN_00000057.TM2_0000 | room_table_night | 0.852 | room_table (14.445) | 13.593 | 2 |
| 66 | bg | SCENEDAT.BIN_00000066.TM2_0000 | library_evening | 2.094 | library (7.223) | 5.129 | 2 |
| 120 | cg | SCENEDAT.BIN_00000120.TM2_0000 | l_seat | 1.712 | l_seat_2 (3.479) | 1.766 | 2 |
| 121 | cg | SCENEDAT.BIN_00000121.TM2_0000 | l_seat_2 | 1.712 | l_seat (3.489) | 1.777 | 2 |
| 124 | cg | SCENEDAT.BIN_00000124.TM2_0000 | si_confused | 1.828 | si_confused_2 (2.155) | 0.327 | 2 |
| 125 | cg | SCENEDAT.BIN_00000125.TM2_0000 | si_confused_2 | 1.826 | si_confused (2.146) | 0.321 | 2 |
| 133 | cg | SCENEDAT.BIN_00000133.TM2_0000 | mouse | 1.682 | s_tied (65.864) | 64.182 | 2 |
| 225 | cg | SCENEDAT.BIN_00000225.TM2_0000 | si_amulet_2 | 1.943 | si_amulet (2.248) | 0.306 | 2 |
| 226 | cg | SCENEDAT.BIN_00000226.TM2_0000 | si_kiss | 1.640 | k_cute_3 (71.010) | 69.370 | 2 |
| 241 | cg | SCENEDAT.BIN_00000241.TM2_0000 | t_sick_2 | 1.966 | t_sick (4.191) | 2.225 | 2 |
| 254 | cg | SCENEDAT.BIN_00000254.TM2_0000 | k_knee | 1.549 | k_lie (60.602) | 59.053 | 2 |
| 263 | cg | SCENEDAT.BIN_00000263.TM2_0000 | h_ring_2 | 2.012 | h_ring (3.487) | 1.475 | 2 |
| 265 | cg | SCENEDAT.BIN_00000265.TM2_0000 | h_bed | 1.649 | h_bed_2 (2.046) | 0.397 | 2 |
| 272 | cg | SCENEDAT.BIN_00000272.TM2_0000 | ha_crying | 1.784 | ha_zero (63.492) | 61.708 | 2 |
| 277 | cg | SCENEDAT.BIN_00000277.TM2_0000 | si_earth | 1.847 | l_hug_s (66.178) | 64.331 | 2 |
| 278 | cg | SCENEDAT.BIN_00000278.TM2_0000 | l_hug | 1.729 | l_hug_2 (2.338) | 0.609 | 2 |
| 280 | cg | SCENEDAT.BIN_00000280.TM2_0000 | l_swimsuit_sit | 1.932 | l_swimsuit_sit_2 (2.981) | 1.049 | 2 |
| 281 | cg | SCENEDAT.BIN_00000281.TM2_0000 | l_swimsuit_sit_2 | 1.937 | l_swimsuit_sit (3.003) | 1.066 | 2 |
| 283 | cg | SCENEDAT.BIN_00000283.TM2_0000 | si_sailor | 1.532 | si_sailor_2 (2.043) | 0.511 | 2 |
| 285 | cg | SCENEDAT.BIN_00000285.TM2_0000 | s_t_classroom | 1.727 | s_t_classroom_2 (1.868) | 0.141 | 2 |
| 286 | cg | SCENEDAT.BIN_00000286.TM2_0000 | s_t_classroom_2 | 1.726 | s_t_classroom (1.884) | 0.159 | 2 |
| 291 | cg | SCENEDAT.BIN_00000291.TM2_0000 | s_k_lie | 1.694 | s_k_lie_2 (2.598) | 0.904 | 2 |
| 299 | cg | SCENEDAT.BIN_00000299.TM2_0000 | ha_hug_s_3 | 1.380 | ha_hug_s_2 (1.471) | 0.091 | 2 |
| 51 | bg | SCENEDAT.BIN_00000051.TM2_0000 | theatre_entrance_evening | 2.062 | theatre_entrance (40.007) | 37.945 | 1 |
| 134 | cg | SCENEDAT.BIN_00000134.TM2_0000 | mouse_2 | 1.643 | l_hug_s (53.447) | 51.805 | 1 |
| 136 | cg | SCENEDAT.BIN_00000136.TM2_0000 | l_cast_3 | 2.108 | ak_sky (46.271) | 44.163 | 1 |
| 142 | cg | SCENEDAT.BIN_00000142.TM2_0000 | l_dress | 2.032 | t_dress (19.351) | 17.319 | 1 |
| 143 | cg | SCENEDAT.BIN_00000143.TM2_0000 | si_dress | 2.141 | h_dress (12.234) | 10.093 | 1 |
| 144 | cg | SCENEDAT.BIN_00000144.TM2_0000 | t_dress | 2.165 | si_dress (16.927) | 14.762 | 1 |
| 145 | cg | SCENEDAT.BIN_00000145.TM2_0000 | k_dress | 1.932 | l_dress (29.871) | 27.939 | 1 |
| 146 | cg | SCENEDAT.BIN_00000146.TM2_0000 | h_dress | 2.183 | si_dress (12.390) | 10.206 | 1 |
| 147 | cg | SCENEDAT.BIN_00000147.TM2_0000 | ha_dress | 1.974 | h_dress (26.539) | 24.565 | 1 |
| 186 | cg | SCENEDAT.BIN_00000186.TM2_0000 | l_s_sleep_2 | 1.697 | l_s_sleep (10.811) | 9.114 | 1 |
| 194 | cg | SCENEDAT.BIN_00000194.TM2_0000 | l_s_stick_2 | 1.257 | l_s_stick_4 (2.015) | 0.758 | 1 |
| 195 | cg | SCENEDAT.BIN_00000195.TM2_0000 | l_s_stick_3 | 1.261 | l_s_stick (2.022) | 0.761 | 1 |
| 211 | cg | SCENEDAT.BIN_00000211.TM2_0000 | l_hug_s | 1.551 | mouse_2 (53.902) | 52.351 | 1 |
| 212 | cg | SCENEDAT.BIN_00000212.TM2_0000 | l_kiss | 1.417 | l_ear_3 (62.838) | 61.421 | 1 |
| 222 | cg | SCENEDAT.BIN_00000222.TM2_0000 | si_watch_2 | 1.848 | si_watch (2.580) | 0.732 | 1 |
| 238 | cg | SCENEDAT.BIN_00000238.TM2_0000 | t_promise | 1.704 | t_promise_2 (2.075) | 0.370 | 1 |
| 239 | cg | SCENEDAT.BIN_00000239.TM2_0000 | t_promise_2 | 1.698 | t_promise (2.104) | 0.407 | 1 |
| 243 | cg | SCENEDAT.BIN_00000243.TM2_0000 | t_sick_4 | 2.009 | t_sick_3 (4.009) | 2.000 | 1 |
| 245 | cg | SCENEDAT.BIN_00000245.TM2_0000 | t_kiss | 1.801 | l_s_sleep (61.432) | 59.630 | 1 |
| 246 | cg | SCENEDAT.BIN_00000246.TM2_0000 | k_t | 1.798 | k_dress (58.771) | 56.973 | 1 |
| 251 | cg | SCENEDAT.BIN_00000251.TM2_0000 | k_wounded | 1.886 | h_ring_2 (52.020) | 50.134 | 1 |
| 255 | cg | SCENEDAT.BIN_00000255.TM2_0000 | k_cute_3 | 2.362 | k_dress (53.955) | 51.592 | 1 |
| 257 | cg | SCENEDAT.BIN_00000257.TM2_0000 | h_hug_s | 1.707 | h_hug_s_2 (1.882) | 0.175 | 1 |
| 258 | cg | SCENEDAT.BIN_00000258.TM2_0000 | h_hug_s_2 | 1.707 | h_hug_s (1.875) | 0.168 | 1 |
| 260 | cg | SCENEDAT.BIN_00000260.TM2_0000 | h_table | 2.142 | h_table_2 (2.518) | 0.376 | 1 |
| 261 | cg | SCENEDAT.BIN_00000261.TM2_0000 | h_table_2 | 2.130 | h_table (2.511) | 0.381 | 1 |
| 262 | cg | SCENEDAT.BIN_00000262.TM2_0000 | h_ring | 1.995 | h_ring_2 (3.459) | 1.463 | 1 |
| 264 | cg | SCENEDAT.BIN_00000264.TM2_0000 | h_w_2 | 1.473 | ha_forest (60.254) | 58.781 | 1 |
| 266 | cg | SCENEDAT.BIN_00000266.TM2_0000 | h_bed_2 | 1.634 | h_bed (2.013) | 0.379 | 1 |
| 267 | cg | SCENEDAT.BIN_00000267.TM2_0000 | h_kiss | 1.564 | h_kiss_2 (24.834) | 23.270 | 1 |
| 276 | cg | SCENEDAT.BIN_00000276.TM2_0000 | ha_kiss | 1.815 | ha_sick_4 (63.202) | 61.386 | 1 |
| 279 | cg | SCENEDAT.BIN_00000279.TM2_0000 | l_hug_2 | 1.741 | l_hug (2.367) | 0.626 | 1 |
| 282 | cg | SCENEDAT.BIN_00000282.TM2_0000 | si_hug | 1.984 | ha_zero (72.277) | 70.293 | 1 |
| 289 | cg | SCENEDAT.BIN_00000289.TM2_0000 | t_cook_3 | 2.061 | t_cook_2 (2.270) | 0.208 | 1 |
| 290 | cg | SCENEDAT.BIN_00000290.TM2_0000 | s_k_fireworks | 2.306 | k_wounded (61.198) | 58.892 | 1 |
| 292 | cg | SCENEDAT.BIN_00000292.TM2_0000 | s_k_lie_2 | 1.682 | s_k_lie (2.625) | 0.943 | 1 |
| 297 | cg | SCENEDAT.BIN_00000297.TM2_0000 | ha_hug_s | 1.374 | ha_hug_s_2 (2.008) | 0.633 | 1 |
| 298 | cg | SCENEDAT.BIN_00000298.TM2_0000 | ha_hug_s_2 | 1.373 | ha_hug_s_3 (1.467) | 0.094 | 1 |

## Strong matches NOT used in scripts

| id | kind | stem | name | MAE |
|---|---|---|---|---|
| 23 | bg | SCENEDAT.BIN_00000023.TM2_0000 | classroom | 2.055 |
| 24 | bg | SCENEDAT.BIN_00000024.TM2_0000 | classroom_evening | 2.343 |
| 25 | bg | SCENEDAT.BIN_00000025.TM2_0000 | classroom_night | 1.867 |
| 29 | bg | SCENEDAT.BIN_00000029.TM2_0000 | osman_cabinet | 1.275 |
| 32 | bg | SCENEDAT.BIN_00000032.TM2_0000 | kitchen | 2.416 |
| 33 | bg | SCENEDAT.BIN_00000033.TM2_0000 | kitchen_evening | 2.497 |
| 34 | bg | SCENEDAT.BIN_00000034.TM2_0000 | kitchen_night | 2.240 |
| 39 | bg | SCENEDAT.BIN_00000039.TM2_0000 | town_evening | 2.527 |
| 40 | bg | SCENEDAT.BIN_00000040.TM2_0000 | town_night | 1.837 |
| 46 | bg | SCENEDAT.BIN_00000046.TM2_0000 | cafe_night | 1.333 |
| 47 | bg | SCENEDAT.BIN_00000047.TM2_0000 | cafe_entrance | 1.997 |
| 73 | bg | SCENEDAT.BIN_00000073.TM2_0000 | tower_night | 1.907 |
| 74 | bg | SCENEDAT.BIN_00000074.TM2_0000 | dungeon | 1.269 |
| 78 | bg | SCENEDAT.BIN_00000078.TM2_0000 | si_room | 1.656 |
| 79 | bg | SCENEDAT.BIN_00000079.TM2_0000 | si_room_evening | 1.675 |
| 80 | bg | SCENEDAT.BIN_00000080.TM2_0000 | si_room_night | 1.396 |
| 81 | bg | SCENEDAT.BIN_00000081.TM2_0000 | town2 | 2.241 |
| 82 | bg | SCENEDAT.BIN_00000082.TM2_0000 | library_table | 1.476 |
| 83 | bg | SCENEDAT.BIN_00000083.TM2_0000 | library_table_evening | 1.631 |
| 84 | bg | SCENEDAT.BIN_00000084.TM2_0000 | library_table_night | 1.321 |
| 86 | bg | SCENEDAT.BIN_00000086.TM2_0000 | forest_evening | 4.609 |
| 87 | bg | SCENEDAT.BIN_00000087.TM2_0000 | forest_night | 2.641 |
| 88 | bg | SCENEDAT.BIN_00000088.TM2_0000 | choice_portrait | 2.185 |
| 89 | bg | SCENEDAT.BIN_00000089.TM2_0000 | sky_evening | 1.586 |
| 90 | bg | SCENEDAT.BIN_00000090.TM2_0000 | sky_night | 1.826 |
| 91 | bg | SCENEDAT.BIN_00000091.TM2_0000 | room | 2.241 |
| 92 | bg | SCENEDAT.BIN_00000092.TM2_0000 | room_evening | 2.252 |
| 93 | bg | SCENEDAT.BIN_00000093.TM2_0000 | room_night | 2.239 |
| 100 | cg | SCENEDAT.BIN_00000100.TM2_0000 | ak_appear | 1.813 |
| 101 | cg | SCENEDAT.BIN_00000101.TM2_0000 | ak_sky | 1.548 |
| 103 | cg | SCENEDAT.BIN_00000103.TM2_0000 | ha_forest | 1.941 |
| 104 | cg | SCENEDAT.BIN_00000104.TM2_0000 | ha_forest_open | 1.925 |
| 105 | cg | SCENEDAT.BIN_00000105.TM2_0000 | ha_forest_open | 2.233 |
| 106 | cg | SCENEDAT.BIN_00000106.TM2_0000 | ha_hug | 1.492 |
| 107 | cg | SCENEDAT.BIN_00000107.TM2_0000 | ha_hug_2 | 1.841 |
| 108 | cg | SCENEDAT.BIN_00000108.TM2_0000 | ha_hug_3 | 1.797 |
| 109 | cg | SCENEDAT.BIN_00000109.TM2_0000 | l_si_agreement | 2.297 |
| 110 | cg | SCENEDAT.BIN_00000110.TM2_0000 | l_k_fight | 2.432 |
| 112 | cg | SCENEDAT.BIN_00000112.TM2_0000 | l_k_fight_3 | 2.450 |
| 113 | cg | SCENEDAT.BIN_00000113.TM2_0000 | l_k_fight_4 | 2.445 |
| 114 | cg | SCENEDAT.BIN_00000114.TM2_0000 | l_si_sleep | 2.268 |
| 115 | cg | SCENEDAT.BIN_00000115.TM2_0000 | s_bedding | 1.842 |
| 116 | cg | SCENEDAT.BIN_00000116.TM2_0000 | s_bedding_2 | 1.846 |
| 117 | cg | SCENEDAT.BIN_00000117.TM2_0000 | k_hug_2 | 2.315 |
| 118 | cg | SCENEDAT.BIN_00000118.TM2_0000 | k_hug | 2.015 |
| 119 | cg | SCENEDAT.BIN_00000119.TM2_0000 | k_hug_3 | 2.033 |
| 161 | cg | SCENEDAT.BIN_00000161.TM2_0000 | l_stepon_s | 1.359 |
| 165 | cg | SCENEDAT.BIN_00000165.TM2_0000 | s_dog | 1.763 |
| 217 | cg | SCENEDAT.BIN_00000217.TM2_0000 | si_bag | 1.666 |
| 218 | cg | SCENEDAT.BIN_00000218.TM2_0000 | si_bag_2 | 1.680 |

## Stems with no strong match (used in scripts)

| id | kind | stem | best | MAE | uses |
|---|---|---|---|---|---|
