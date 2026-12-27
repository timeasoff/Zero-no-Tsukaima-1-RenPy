init python:
    import os
    
    def get_localized_path(path):
        base, ext = os.path.splitext(path)

        if _preferences.language == "japanese": 
            localized = f"{base}_jp{ext}"
        elif _preferences.language == "russian":
            localized = f"{base}_ru{ext}"
            
        if renpy.loadable(localized):
            return localized
        return path


# ==== IMAGES ====
image bg overlay = "bg/overlay.webp"

# forest
image bg forest = "bg/forest.webp"
image bg forest_evening = "bg/forest_evening.webp"
image bg forest_night = "bg/forest_night.webp"
image bg forest_blurred = "bg/forest_blurred.webp"

# sky
image bg sky = "bg/sky.webp"
image bg sky_night = "bg/sky_night.webp"
image bg sky_evening = "bg/sky_evening.webp"

# TOWN

# town_square
image bg town_square = "bg/town_square.webp"
image bg town_square_evening = "bg/town_square_evening.webp"
image bg town_square_night = "bg/town_square_night.webp"
image bg town_square_ruined = "bg/town_square_ruined.webp"
image bg town_square_night_blurred = "bg/town_square_night_blurred.webp"

# town
image bg town = "bg/town.webp"
image bg town_evening = "bg/town_evening.webp"
image bg town_night = "bg/town_night.webp"

# cafe
image bg cafe = "bg/cafe.webp"
image bg cafe_evening = "bg/cafe_evening.webp"
image bg cafe_night = "bg/cafe_night.webp"

# cafe_entrance
image bg cafe_entrance = "bg/cafe_entrance.webp"
image bg cafe_entrance_evening = "bg/cafe_entrance_evening.webp"
image bg cafe_entrance_night = "bg/cafe_entrance_night.webp"

# ACADEMY

# yard
image bg yard = "bg/yard.webp"
image bg yard_evening = "bg/yard_evening.webp"
image bg yard_night = "bg/yard_night.webp"
image bg yard_night_blurred = "bg/yard_night_blurred.webp"
image bg yard_ruined = "bg/yard_ruined.webp"
image bg yard_ruined_evening = "bg/yard_ruined_evening.webp"
image bg yard_ruined_night = "bg/yard_ruined_night.webp"

# classroom
image bg classroom = "bg/classroom.webp"
image bg classroom_evening = "bg/classroom_evening.webp"
image bg classroom_night = "bg/classroom_night.webp"

# kitchen
image bg kitchen = "bg/kitchen.webp"
image bg kitchen_evening = "bg/kitchen_evening.webp"
image bg kitchen_night = "bg/kitchen_night.webp"

# osman cabinet
image bg osman_cabinet = "bg/osman_cabinet.webp"
image bg osman_cabinet_evening = "bg/osman_cabinet_evening.webp"
image bg osman_cabinet_night = "bg/osman_cabinet_night.webp"

# library
image bg library = "bg/library.webp"
image bg library_evening = "bg/library_evening.webp"
image bg library_night = "bg/library_night.webp"

# library_table
image bg library_table = "bg/library_table.webp"
image bg library_table_evening = "bg/library_table_evening.webp"
image bg library_table_night = "bg/library_table_night.webp"

# siesta room
image bg si_room = "bg/si_room.webp"
image bg si_room_evening = "bg/si_room_evening.webp"
image bg si_room_night = "bg/si_room_night.webp"

#hallway
image bg hallway = "bg/hallway.webp"
image bg hallway_evening = "bg/hallway_evening.webp"
image bg hallway_night = "bg/hallway_night.webp"
#hallway_down
image bg hallway_down = "bg/hallway_down.webp"
image bg hallway_down_evening = "bg/hallway_down_evening.webp"
image bg hallway_down_night = "bg/hallway_down_night.webp"

#louise_room
image bg louise_room = "bg/louise_room.webp"
image bg louise_room_evening = "bg/louise_room_evening.webp"
image bg louise_room_night = "bg/louise_room_night.webp"

image bg room = "bg/room.webp"
image bg room_evening = "bg/room_evening.webp"
image bg room_night = "bg/room_night.webp"

#kirche_room
image bg kirche_room = "bg room"
image bg kirche_room_evening = "bg room_evening"
image bg kirche_room_night = "bg room_night"

#tabitha_room
image bg tabitha_room = "bg room"
image bg tabitha_room_evening = "bg room_evening"
image bg tabitha_room_night = "bg room_night"

#dining_hall
image bg dining_hall = "bg/dining_hall.webp"
image bg dining_hall_evening = "bg/dining_hall_evening.webp"
image bg dining_hall_night = "bg/dining_hall_night.webp"

# ==== CG ==== 

image cg terrorist = "cg/terrorist.webp"
image cg terrorist2 = "cg/terrorist2.webp"
image cg terrorist3 = "cg/terrorist3.webp"

image cg l_s_forest_l_speak = "cg/l_s_forest_l_speak.webp"
image cg l_s_forest_l_s_speak = "cg/l_s_forest_l_s_speak.webp"
image cg l_s_forest = "cg/l_s_forest.webp"
image cg l_forest = "cg/l_forest.webp"
image cg l_s_forest_s_speak = "cg/l_s_forest_s_speak.webp"

image cg ha_forest = "cg/ha_forest.webp"
image cg ha_forest_open = "cg/ha_forest_open.webp"

image cg ha_sick = "cg/ha_sick.webp"
image cg ha_sick_2 = "cg/ha_sick_2.webp"
image cg ha_sick_3 = "cg/ha_sick_3.webp"
image cg ha_sick_4 = "cg/ha_sick_4.webp"
image cg ha_sick_5 = "cg/ha_sick_5.webp"

image cg si_wakeup = "cg/si_wakeup.webp"
image cg si_wakeup_2 = "cg/si_wakeup_2.webp"

image cg ha_hug= "cg/ha_hug.webp"
image cg ha_hug_2 = "cg/ha_hug_2.webp"
image cg ha_hug_3 = "cg/ha_hug_3.webp"

image cg k_hug= "cg/k_hug.webp"
image cg k_hug_2 = "cg/k_hug_2.webp"
image cg k_hug_3 = "cg/k_hug_3.webp"

image cg butterbrot = "cg/butterbrot.webp"

image cg ready_to_blow = "cg/ready_to_blow.webp"
image cg ready_to_blow_2 = "cg/ready_to_blow_2.webp"

image l_feed = "cg/l_feed.webp"
image l_feed_2 = "cg/l_feed_2.webp"
image l_feed_3 = "cg/l_feed_3.webp"

image t_library_read = "cg/t_library_read.webp"
image t_library_read_2 = "cg/t_library_read_2.webp"
image t_library_read_3 = "cg/t_library_read_3.webp"
image t_library_read_4 = "cg/t_library_read_4.webp"

image cg t_massage = "cg/t_massage.webp"
image cg t_massage_2 = "cg/t_massage_2.webp"
image cg t_massage_3 = "cg/t_massage_3.webp"
image cg ha_moon = "cg/ha_moon.webp"

# chapter 3 (project ch2): Louise/Kirche clash; Akina's first appearance
image cg l_k_fight = "cg/l_k_fight.webp"
image cg l_k_fight_2 = "cg/l_k_fight_2.webp"
image cg l_k_fight_3 = "cg/l_k_fight_3.webp"
image cg l_k_fight_4 = "cg/l_k_fight_4.webp"
image cg ak_appear = "cg/ak_appear.webp"
image cg ak_sky = "cg/ak_sky.webp"
image cg l_si_agreement = "cg/l_si_agreement.webp"
image cg ha_crying = "cg/ha_crying.webp"
image cg l_stepon_s = "cg/l_stepon_s.webp"



image cg ak_appear_evening = "cg/ak_appear_evening.webp"
image cg l_milk = "cg/l_milk.webp"
image cg k_swim = "cg/k_swim.webp"
image cg s_ha_book = "cg/s_ha_book.webp"
image cg l_si_sleep = "cg/l_si_sleep.webp"
image cg si_bag = "cg/si_bag.webp"
image cg si_bag_2 = "cg/si_bag_2.webp"
image cg s_bedding = "cg/s_bedding.webp"
image cg s_bedding_2 = "cg/s_bedding_2.webp"





# ==== MUSIC ====
define audio.t1 = "audio/bgm/t1.ogg"
define audio.t2 = "audio/bgm/t2.ogg"
define audio.t3 = "audio/bgm/t3.ogg"
define audio.t4 = "audio/bgm/t4.ogg"
define audio.t5 = "audio/bgm/t5.ogg"
define audio.t6 = "audio/bgm/t6.ogg"
define audio.t7 = "audio/bgm/t7.ogg"
define audio.t8 = "audio/bgm/t8.ogg"
define audio.t9 = "audio/bgm/t9.ogg"
define audio.t10 = "audio/bgm/t10.ogg"
define audio.t11 = "audio/bgm/t11.ogg"
define audio.t12 = "audio/bgm/t12.ogg"
define audio.t13 = "audio/bgm/t13.ogg"
define audio.t14 = "audio/bgm/t14.ogg"
define audio.t15 = "audio/bgm/t15.ogg"
define audio.t16 = "audio/bgm/t16.ogg"
define audio.t17 = "audio/bgm/t17.ogg"
define audio.t18 = "audio/bgm/t18.ogg"
define audio.t19 = "audio/bgm/t19.ogg"
define audio.t20 = "audio/bgm/t20.ogg"
define audio.t21 = "audio/bgm/t21.ogg"
define audio.t22 = "audio/bgm/t22.ogg"
define audio.t23 = "audio/bgm/t23.ogg"
define audio.t24 = "audio/bgm/t24.ogg"
define audio.t25 = "audio/bgm/t25.ogg"
define audio.t26 = "audio/bgm/t26.ogg"
define audio.t27 = "audio/bgm/t27.ogg"
define audio.t28 = "audio/bgm/t28.ogg"
define audio.t29 = "audio/bgm/t29.ogg"
define audio.t30 = "audio/bgm/t30.ogg"
define audio.t31 = "audio/bgm/t31.ogg"
define audio.t32 = "audio/bgm/t32.ogg"

# ==== SOUNDS ====
define audio.blow = "audio/sfx/blow.ogg"
define audio.blow_2 = "audio/sfx/blow_2.ogg"
define audio.punch = "audio/sfx/punch.ogg"
define audio.take_sword = "audio/sfx/take_sword.ogg"
define audio.knock_door = "audio/sfx/knock_door.ogg"
define audio.close_door = "audio/sfx/close_door.ogg"
define audio.open_door = "audio/sfx/open_door.ogg"
define audio.read = "audio/sfx/read.ogg"


# ==== MAGE: сдвиг к краю кадра (2026-11-23) ====
# Раньше здесь был `image mage = Transform(..., xoffset=-215)`, но такой
# оффсет применялся в ЛЮБОЙ позиции — mage уезжал влево и в центре, и справа.
# Перенёс сдвиг в show_sprites.rpy, где известен слот (только "left").
# Явный image оставлять не нужно — mage берётся авто-поиском по mage.webp.

# ==== SE: алиасы звуков из SOUND_ID.BIN (автоматически) ====
# Создано tools/media/insert_se_events.py — не редактировать вручную.
# Файлы: game/audio/sfx/sfx_<ID>.ogg
define audio.sfx_0036 = "audio/sfx/sfx_0036.ogg"
define audio.sfx_0037 = "audio/sfx/sfx_0037.ogg"
define audio.sfx_0039 = "audio/sfx/sfx_0039.ogg"
define audio.sfx_0042 = "audio/sfx/sfx_0042.ogg"
define audio.sfx_0044 = "audio/sfx/sfx_0044.ogg"
define audio.sfx_0053 = "audio/sfx/sfx_0053.ogg"
define audio.sfx_0055 = "audio/sfx/sfx_0055.ogg"
define audio.sfx_0056 = "audio/sfx/sfx_0056.ogg"
define audio.sfx_0057 = "audio/sfx/sfx_0057.ogg"
define audio.sfx_0058 = "audio/sfx/sfx_0058.ogg"
define audio.sfx_0059 = "audio/sfx/sfx_0059.ogg"
define audio.sfx_0061 = "audio/sfx/sfx_0061.ogg"
define audio.sfx_0062 = "audio/sfx/sfx_0062.ogg"
define audio.sfx_0063 = "audio/sfx/sfx_0063.ogg"
define audio.sfx_0064 = "audio/sfx/sfx_0064.ogg"
define audio.sfx_0065 = "audio/sfx/sfx_0065.ogg"
define audio.sfx_0066 = "audio/sfx/sfx_0066.ogg"
define audio.sfx_0067 = "audio/sfx/sfx_0067.ogg"
define audio.sfx_0068 = "audio/sfx/sfx_0068.ogg"
define audio.sfx_0069 = "audio/sfx/sfx_0069.ogg"
define audio.sfx_0071 = "audio/sfx/sfx_0071.ogg"
define audio.sfx_0072 = "audio/sfx/sfx_0072.ogg"
define audio.sfx_0075 = "audio/sfx/sfx_0075.ogg"
define audio.sfx_0077 = "audio/sfx/sfx_0077.ogg"
define audio.sfx_0080 = "audio/sfx/sfx_0080.ogg"
define audio.sfx_0081 = "audio/sfx/sfx_0081.ogg"
define audio.sfx_0082 = "audio/sfx/sfx_0082.ogg"
define audio.sfx_0085 = "audio/sfx/sfx_0085.ogg"
define audio.sfx_0087 = "audio/sfx/sfx_0087.ogg"
define audio.sfx_0088 = "audio/sfx/sfx_0088.ogg"
define audio.sfx_0094 = "audio/sfx/sfx_0094.ogg"
define audio.sfx_0095 = "audio/sfx/sfx_0095.ogg"
# ==== /SE ====

# ==== pixel-verified decimal-stem assets (2026-11-30) ====
image bg royal_reception_room = "bg/royal_reception_room.webp"
image bg royal_reception_room_evening = "bg/royal_reception_room_evening.webp"
image bg royal_reception_room_night = "bg/royal_reception_room_night.webp"
image bg room_bed = "bg/room_bed.webp"
image bg room_bed_evening = "bg/room_bed_evening.webp"
image bg room_bed_night = "bg/room_bed_night.webp"
image bg theatre_entrance = "bg/theatre_entrance.webp"
image bg theatre_entrance_evening = "bg/theatre_entrance_evening.webp"
image bg theatre_entrance_night = "bg/theatre_entrance_night.webp"
image bg theatre_inside_2 = "bg/theatre_inside_2.webp"
image bg theatre_inside = "bg/theatre_inside.webp"
image bg room_table = "bg/room_table.webp"
image bg room_table_night = "bg/room_table_night.webp"
image bg royal_hallway = "bg/royal_hallway.webp"
image bg royal_hallway_evening = "bg/royal_hallway_evening.webp"
image bg royal_hallway_night = "bg/royal_hallway_night.webp"
image bg royal_room_night = "bg/royal_room_night.webp"
image bg tower = "bg/tower.webp"
image cg l_seat = "cg/l_seat.webp"
image cg l_seat_2 = "cg/l_seat_2.webp"
image cg l_seat_3 = "cg/l_seat_3.webp"
image cg l_seat_4 = "cg/l_seat_4.webp"
image cg si_confused = "cg/si_confused.webp"
image cg si_confused_2 = "cg/si_confused_2.webp"
image cg s_ha_lie = "cg/s_ha_lie.webp"
image cg s_ha_lie_2 = "cg/s_ha_lie_2.webp"
image cg s_ha_lie_3 = "cg/s_ha_lie_3.webp"
image cg l_s_sylphid = "cg/l_s_sylphid.webp"
image cg l_s_sylphid_2 = "cg/l_s_sylphid_2.webp"
image cg cat = "cg/cat.webp"
image cg cat_2 = "cg/cat_2.webp"
image cg mouse = "cg/mouse.webp"
image cg mouse_2 = "cg/mouse_2.webp"
image cg h_palace = "cg/h_palace.webp"
image cg l_cast_3 = "cg/l_cast_3.webp"
image cg ha_school = "cg/ha_school.webp"
image cg ha_school_2 = "cg/ha_school_2.webp"
image cg cat_ak = "cg/cat_ak.webp"
image cg l_cast = "cg/l_cast.webp"
image cg l_cast_2 = "cg/l_cast_2.webp"
image cg l_dress = "cg/l_dress.webp"
image cg si_dress = "cg/si_dress.webp"
image cg t_dress = "cg/t_dress.webp"
image cg k_dress = "cg/k_dress.webp"
image cg h_dress = "cg/h_dress.webp"
image cg ha_dress = "cg/ha_dress.webp"
image cg zero = "cg/zero.webp"
image cg l_stepon_s_2 = "cg/l_stepon_s_2.webp"
image cg l_stepon_s_3 = "cg/l_stepon_s_3.webp"
image cg s_dog_2 = "cg/s_dog_2.webp"
image cg s_dog_3 = "cg/s_dog_3.webp"
image cg s_tied = "cg/s_tied.webp"
image cg s_tied_2 = "cg/s_tied_2.webp"
image cg l_door = "cg/l_door.webp"
image cg l_door_2 = "cg/l_door_2.webp"
image cg l_door_3 = "cg/l_door_3.webp"
image cg s_dress = "cg/s_dress.webp"
image cg s_dress_2 = "cg/s_dress_2.webp"
image cg s_dress_3 = "cg/s_dress_3.webp"
image cg l_whip = "cg/l_whip.webp"
image cg l_whip_2 = "cg/l_whip_2.webp"
image cg l_whip_3 = "cg/l_whip_3.webp"
image cg l_ear = "cg/l_ear.webp"
image cg l_ear_2 = "cg/l_ear_2.webp"
image cg l_ear_3 = "cg/l_ear_3.webp"
image cg l_s_sleep = "cg/l_s_sleep.webp"
image cg l_s_sleep_2 = "cg/l_s_sleep_2.webp"
image cg l_swimsuit = "cg/l_swimsuit.webp"
image cg l_swimsuit_2 = "cg/l_swimsuit_2.webp"
image cg l_swimsuit_3 = "cg/l_swimsuit_3.webp"
image cg s_l_lie = "cg/s_l_lie.webp"
image cg s_l_lie_2 = "cg/s_l_lie_2.webp"
image cg s_l_lie_3 = "cg/s_l_lie_3.webp"
image cg l_s_stick = "cg/l_s_stick.webp"
image cg l_s_stick_2 = "cg/l_s_stick_2.webp"
image cg l_s_stick_3 = "cg/l_s_stick_3.webp"
image cg l_s_stick_4 = "cg/l_s_stick_4.webp"
image cg l_read = "cg/l_read.webp"
image cg l_read_2 = "cg/l_read_2.webp"
image cg l_read_3 = "cg/l_read_3.webp"
image cg l_dress_sit = "cg/l_dress_sit.webp"
image cg h_l_audience = "cg/h_l_audience.webp"
image cg h_l_audience_2 = "cg/h_l_audience_2.webp"
image cg l_hug_s = "cg/l_hug_s.webp"
image cg l_kiss = "cg/l_kiss.webp"
image cg si_knit = "cg/si_knit.webp"
image cg si_knit_2 = "cg/si_knit_2.webp"
image cg si_watch = "cg/si_watch.webp"
image cg si_watch_2 = "cg/si_watch_2.webp"
image cg si_cook = "cg/si_cook.webp"
image cg si_amulet = "cg/si_amulet.webp"
image cg si_amulet_2 = "cg/si_amulet_2.webp"
image cg si_kiss = "cg/si_kiss.webp"
image cg si_zero = "cg/si_zero.webp"
image cg t_sylphid = "cg/t_sylphid.webp"
image cg t_sylphid_2 = "cg/t_sylphid_2.webp"
image cg t_promise = "cg/t_promise.webp"
image cg t_promise_2 = "cg/t_promise_2.webp"
image cg t_sick = "cg/t_sick.webp"
image cg t_sick_2 = "cg/t_sick_2.webp"
image cg t_sick_4 = "cg/t_sick_4.webp"
image cg t_s_up = "cg/t_s_up.webp"
image cg t_kiss = "cg/t_kiss.webp"
image cg k_t = "cg/k_t.webp"
image cg s_k_fight = "cg/s_k_fight.webp"
image cg k_lie = "cg/k_lie.webp"
image cg k_magic = "cg/k_magic.webp"
image cg k_wounded = "cg/k_wounded.webp"
image cg k_cute = "cg/k_cute.webp"
image cg k_cute_2 = "cg/k_cute_2.webp"
image cg k_knee = "cg/k_knee.webp"
image cg k_cute_3 = "cg/k_cute_3.webp"
image cg h_w = "cg/h_w.webp"
image cg h_hug_s = "cg/h_hug_s.webp"
image cg h_hug_s_2 = "cg/h_hug_s_2.webp"
image cg s_h_lie = "cg/s_h_lie.webp"
image cg h_table = "cg/h_table.webp"
image cg h_table_2 = "cg/h_table_2.webp"
image cg h_ring = "cg/h_ring.webp"
image cg h_ring_2 = "cg/h_ring_2.webp"
image cg h_w_2 = "cg/h_w_2.webp"
image cg h_bed = "cg/h_bed.webp"
image cg h_bed_2 = "cg/h_bed_2.webp"
image cg h_kiss = "cg/h_kiss.webp"
image cg h_kiss_2 = "cg/h_kiss_2.webp"
image cg ha_zero = "cg/ha_zero.webp"
image cg ha_naked = "cg/ha_naked.webp"
image cg ha_writing = "cg/ha_writing.webp"
image cg ha_writing_2 = "cg/ha_writing_2.webp"
image cg ha_kiss = "cg/ha_kiss.webp"
image cg si_earth = "cg/si_earth.webp"
image cg l_hug = "cg/l_hug.webp"
image cg l_hug_2 = "cg/l_hug_2.webp"
image cg l_swimsuit_sit = "cg/l_swimsuit_sit.webp"
image cg l_swimsuit_sit_2 = "cg/l_swimsuit_sit_2.webp"
image cg si_hug = "cg/si_hug.webp"
image cg si_sailor = "cg/si_sailor.webp"
image cg si_sailor_2 = "cg/si_sailor_2.webp"
image cg s_t_classroom = "cg/s_t_classroom.webp"
image cg s_t_classroom_2 = "cg/s_t_classroom_2.webp"
image cg t_cook = "cg/t_cook.webp"
image cg t_cook_2 = "cg/t_cook_2.webp"
image cg t_cook_3 = "cg/t_cook_3.webp"
image cg s_k_fireworks = "cg/s_k_fireworks.webp"
image cg s_k_lie = "cg/s_k_lie.webp"
image cg s_k_lie_2 = "cg/s_k_lie_2.webp"
image cg h_kiss_3 = "cg/h_kiss_3.webp"
image cg h_seat = "cg/h_seat.webp"
image cg h_seat_2 = "cg/h_seat_2.webp"
image cg h_seat_3 = "cg/h_seat_3.webp"
image cg ha_hug_s = "cg/ha_hug_s.webp"
image cg ha_hug_s_2 = "cg/ha_hug_s_2.webp"
image cg ha_hug_s_3 = "cg/ha_hug_s_3.webp"
