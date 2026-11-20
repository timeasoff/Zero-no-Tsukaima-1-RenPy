# Заглушки `id(K)` без доказанного имени в `references/image_id_map.csv`

Статус на 2026-11-20: после применения 895 замен осталось **156 id** с незаполненным `filename`, которые реально встречаются в скриптах.

Эти id **не сопоставлены** — имя PIL в справочнике пусто. Подбирать «на глазок» запрещено (AGENTS.md §5, skill assets §3.2): нужна сверка с PS2-оригиналом `SCENEDAT.BIN/*.PNG` (`D:\gameMake\ZnT-1\ZNT_TEST\...`, вне контейнера) или с уже используемыми `game/images/{bg,cg}/*.webp`.

## BG — 21 id, 709 использований

| id | Uses | Chapters | Source (первая находка) |
|---|---:|---|---|
| 54 | 145 | 11; 26; 5; 7 | 06 [BG stage image=+54] |
| 41 | 143 | 12; 13; 14; 15; 25; 26; 27; 5; 7; 8 | 06 [BG stage image=+41] |
| 43 | 119 | 11; 13; 14; 26; 5; 6; 7; 8 | 06 [BG stage image=+43] |
| 35 | 56 | 12; 15; 17; 23; 26; 27; 9 | 10 [BG stage image=+35] |
| 50 | 49 | 12; 25; 5 | 06 [BG stage image=+50] |
| 70 | 30 | 17; 4 | 05 [BG stage image=+70] |
| 52 | 27 | 13; 5; 7 | 06 [BG stage image=+52] |
| 62 | 26 | 12; 15; 23; 24; 26; 27; 4 | 05 [BG stage image=+62] |
| 64 | 24 | 13; 14; 4 | 05 [BG stage image=+64] |
| 71 | 23 | 12; 15; 23; 8 | 09 [BG stage image=+71] |
| 42 | 21 | 26; 8 | 07 [BG stage image=+42] |
| 53 | 14 | 5; 7 | 06 [BG stage image=+53] |
| 36 | 10 | 4 | 05 [BG stage image=+36] |
| 123 | 7 | 4 | 05 [EVENT_CG event image=+123] |
| 37 | 3 | 4 | 05 [BG stage image=+37] |
| 63 | 3 | 4 | 05 [BG stage image=+63] |
| 55 | 2 | 5 | 06 [BG stage image=+55] |
| 57 | 2 | 5 | 06 [BG stage image=+57] |
| 1142 | 2 | 4 | 05 [BG stage image=+1142] |
| 1151 | 2 | 4 | 05 [BG stage image=+1151] |
| 51 | 1 | 26 | 27 [BG stage image=+51] |

## CG — 135 id, 775 использований

| id | Uses | Chapters | Source (первая находка) |
|---|---:|---|---|
| 190 | 41 | extra | 91 [EVENT_CG event image=+190] |
| 182 | 39 | extra | 91 [EVENT_CG event image=+182] |
| 165 | 22 | extra | 90 [EVENT_CG event image=+165] |
| 161 | 21 | extra | 90 [EVENT_CG event image=+161] |
| 176 | 21 | extra | 90 [EVENT_CG event image=+176] |
| 178 | 20 | extra | 90 [EVENT_CG event image=+178] |
| 202 | 19 | 4 | 05 [EVENT_CG event image=+202] |
| 168 | 18 | extra | 90 [EVENT_CG event image=+168] |
| 191 | 18 | extra | 91 [EVENT_CG event image=+191] |
| 188 | 16 | extra | 91 [EVENT_CG event image=+188] |
| 169 | 15 | extra | 90 [EVENT_CG event image=+169] |
| 187 | 15 | extra | 91 [EVENT_CG event image=+187] |
| 192 | 14 | extra | 91 [EVENT_CG event image=+192] |
| 185 | 13 | extra | 91 [EVENT_CG event image=+185] |
| 174 | 11 | extra | 90 [EVENT_CG event image=+174] |
| 177 | 11 | extra | 90 [EVENT_CG event image=+177] |
| 203 | 11 | 4 | 05 [EVENT_CG event image=+203] |
| 256 | 11 | 5 | 06 [EVENT_CG event image=+256] |
| 163 | 10 | extra | 90 [EVENT_CG event image=+163] |
| 193 | 10 | extra | 91 [EVENT_CG event image=+193] |
| 137 | 9 | 4 | 05 [EVENT_CG event image=+137] |
| 167 | 9 | extra | 90 [EVENT_CG event image=+167] |
| 170 | 9 | extra | 90 [EVENT_CG event image=+170] |
| 173 | 9 | extra | 90 [EVENT_CG event image=+173] |
| 207 | 9 | 15; 17; 27; 4 | 05 [EVENT_CG event image=+207] |
| 130 | 8 | 18; 23; 5 | 06 [EVENT_CG event image=+130] |
| 135 | 8 | 15; 17; 23; 26 | 16 [EVENT_CG event image=+135] |
| 236 | 8 | 3 | 04 [EVENT_CG event image=+236] |
| 252 | 8 | 14 | 15 [EVENT_CG event image=+252] |
| 296 | 8 | 9 | 10 [EVENT_CG event image=+296] |
| 123 | 7 | 4 | 05 [EVENT_CG event image=+123] |
| 175 | 7 | extra | 90 [EVENT_CG event image=+175] |
| 183 | 7 | extra | 91 [EVENT_CG event image=+183] |
| 189 | 7 | extra | 91 [EVENT_CG event image=+189] |
| 224 | 7 | 23 | 24 [EVENT_CG event image=+224] |
| 237 | 7 | 3 | 04 [EVENT_CG event image=+237] |
| 259 | 7 | 12; 15; 17; 23 | 13 [EVENT_CG event image=+259] |
| 294 | 7 | 9 | 10 [EVENT_CG event image=+294] |
| 102 | 6 | -; 4 | 05 [EVENT_CG event image=+102] |
| 128 | 6 | 12 | 13 [EVENT_CG event image=+128] |
| 139 | 6 | 12; 15 | 09 [EVENT_CG event image=+139] |
| 140 | 6 | 12; 15; 19; 23; 27 | 09 [EVENT_CG event image=+140] |
| 141 | 6 | 12; 15; 19; 23; 27 | 09 [EVENT_CG event image=+141] |
| 162 | 6 | extra | 90 [EVENT_CG event image=+162] |
| 166 | 6 | extra | 90 [EVENT_CG event image=+166] |
| 172 | 6 | extra | 90 [EVENT_CG event image=+172] |
| 221 | 6 | 22; 5 | 06 [EVENT_CG event image=+221] |
| 253 | 6 | 14 | 15 [EVENT_CG event image=+253] |
| 115 | 5 | 3 | 04 [EVENT_CG event image=+115] |
| 159 | 5 | 18 | 19 [EVENT_CG event image=+159] |
| 184 | 5 | extra | 91 [EVENT_CG event image=+184] |
| 204 | 5 | 5 | 06 [EVENT_CG event image=+204] |
| 206 | 5 | 15; 27; 4 | 05 [EVENT_CG event image=+206] |
| 219 | 5 | 3 | 04 [EVENT_CG event image=+219] |
| 220 | 5 | 3 | 04 [EVENT_CG event image=+220] |
| 227 | 5 | 23 | 24 [EVENT_CG event image=+227] |
| 240 | 5 | 26 | 27 [EVENT_CG event image=+240] |
| 244 | 5 | 25 | 26 [EVENT_CG event image=+244] |
| 248 | 5 | 14 | 15 [EVENT_CG event image=+248] |
| 268 | 5 | 9 | 10 [EVENT_CG event image=+268] |
| 284 | 5 | 24 | 25 [EVENT_CG event image=+284] |
| 287 | 5 | 28 | 29 [EVENT_CG event image=+287] |
| 288 | 5 | 28 | 29 [EVENT_CG event image=+288] |
| 295 | 5 | 9 | 10 [EVENT_CG event image=+295] |
| 116 | 4 | 3 | 04 [EVENT_CG event image=+116] |
| 138 | 4 | 4 | 05 [EVENT_CG event image=+138] |
| 171 | 4 | extra | 90 [EVENT_CG event image=+171] |
| 196 | 4 | extra | 91 [EVENT_CG event image=+196] |
| 218 | 4 | 3 | 04 [EVENT_CG event image=+218] |
| 249 | 4 | 13 | 14 [EVENT_CG event image=+249] |
| 250 | 4 | 13 | 14 [EVENT_CG event image=+250] |
| 293 | 4 | 9 | 10 [EVENT_CG event image=+293] |
| 122 | 3 | 4 | 05 [EVENT_CG event image=+122] |
| 126 | 3 | 12 | 13 [EVENT_CG event image=+126] |
| 127 | 3 | 12 | 13 [EVENT_CG event image=+127] |
| 129 | 3 | 5 | 06 [EVENT_CG event image=+129] |
| 131 | 3 | 5 | 06 [EVENT_CG event image=+131] |
| 132 | 3 | 5 | 06 [EVENT_CG event image=+132] |
| 201 | 3 | 4 | 05 [EVENT_CG event image=+201] |
| 223 | 3 | 22 | 23 [EVENT_CG event image=+223] |
| 270 | 3 | 3 | 04 [EVENT_CG event image=+270] |
| 271 | 3 | 5 | 06 [EVENT_CG event image=+271] |
| 272 | 3 | 3 | 04 [EVENT_CG event image=+272] |
| 120 | 2 | 4 | 05 [EVENT_CG event image=+120] |
| 121 | 2 | 4 | 05 [EVENT_CG event image=+121] |
| 124 | 2 | 4 | 05 [EVENT_CG event image=+124] |
| 125 | 2 | 4 | 05 [EVENT_CG event image=+125] |
| 133 | 2 | 18 | 19 [EVENT_CG event image=+133] |
| 217 | 2 | 3 | 04 [EVENT_CG event image=+217] |
| 225 | 2 | 23 | 24 [EVENT_CG event image=+225] |
| 226 | 2 | 23 | 24 [EVENT_CG event image=+226] |
| 241 | 2 | 26 | 27 [EVENT_CG event image=+241] |
| 254 | 2 | 14 | 15 [EVENT_CG event image=+254] |
| 263 | 2 | 6 | 07 [EVENT_CG event image=+263] |
| 265 | 2 | 8 | 09 [EVENT_CG event image=+265] |
| 277 | 2 | 11; 5 | 06 [EVENT_CG event image=+277] |
| 278 | 2 | 20 | 21 [EVENT_CG event image=+278] |
| 280 | 2 | 20 | 21 [EVENT_CG event image=+280] |
| 281 | 2 | 20 | 21 [EVENT_CG event image=+281] |
| 283 | 2 | 24 | 25 [EVENT_CG event image=+283] |
| 285 | 2 | 28 | 29 [EVENT_CG event image=+285] |
| 286 | 2 | 28 | 29 [EVENT_CG event image=+286] |
| 291 | 2 | 16 | 17 [EVENT_CG event image=+291] |
| 299 | 2 | 11 | 12 [EVENT_CG event image=+299] |
| 134 | 1 | 18 | 19 [EVENT_CG event image=+134] |
| 136 | 1 | 18 | 19 [EVENT_CG event image=+136] |
| 142 | 1 | 5 | 06 [EVENT_CG event image=+142] |
| 143 | 1 | 5 | 06 [EVENT_CG event image=+143] |
| 144 | 1 | 5 | 06 [EVENT_CG event image=+144] |
| 145 | 1 | 5 | 06 [EVENT_CG event image=+145] |
| 186 | 1 | extra | 91 [EVENT_CG event image=+186] |
| 195 | 1 | extra | 91 [EVENT_CG event image=+195] |
| 211 | 1 | 18 | 19 [EVENT_CG event image=+211] |
| 212 | 1 | 19 | 20 [EVENT_CG event image=+212] |
| 222 | 1 | 22 | 06 [EVENT_CG event image=+222] |
| 238 | 1 | 26 | 27 [EVENT_CG event image=+238] |
| 239 | 1 | 26 | 27 [EVENT_CG event image=+239] |
| 243 | 1 | 26 | 27 [EVENT_CG event image=+243] |
| 245 | 1 | 27 | 28 [EVENT_CG event image=+245] |
| 246 | 1 | 25 | 26 [EVENT_CG event image=+246] |
| 251 | 1 | 14 | 15 [EVENT_CG event image=+251] |
| 255 | 1 | 15 | 16 [EVENT_CG event image=+255] |
| 257 | 1 | 5 | 06 [EVENT_CG event image=+257] |
| 262 | 1 | 6 | 07 [EVENT_CG event image=+262] |
| 264 | 1 | 7 | 08 [EVENT_CG event image=+264] |
| 266 | 1 | 8 | 09 [EVENT_CG event image=+266] |
| 267 | 1 | 8 | 09 [EVENT_CG event image=+267] |
| 276 | 1 | 12 | 13 [EVENT_CG event image=+276] |
| 279 | 1 | 20 | 21 [EVENT_CG event image=+279] |
| 282 | 1 | 24 | 25 [EVENT_CG event image=+282] |
| 289 | 1 | 28 | 29 [EVENT_CG event image=+289] |
| 290 | 1 | 16 | 17 [EVENT_CG event image=+290] |
| 292 | 1 | 16 | 17 [EVENT_CG event image=+292] |
| 297 | 1 | 11 | 12 [EVENT_CG event image=+297] |
| 298 | 1 | 11 | 12 [EVENT_CG event image=+298] |

## CHARA — 1 id, 7 использований

| id | Uses | Chapters | Source (первая находка) |
|---|---:|---|---|
| 787 | 7 | 8 | 09 [SPRITE lay8 image=+787] |

## Итого по главам (сколько разных id)

| Глава | id |
|---|---:|
| 3 | 10 |
| 4 | 22 |
| 5 | 22 |
| 6 | 3 |
| 7 | 6 |
| 8 | 8 |
| 9 | 6 |
| 11 | 6 |
| 12 | 13 |
| 13 | 6 |
| 14 | 8 |
| 15 | 12 |
| 16 | 3 |
| 17 | 5 |
| 18 | 6 |
| 19 | 3 |
| 20 | 4 |
| 22 | 3 |
| 23 | 12 |
| 24 | 4 |
| 25 | 4 |
| 26 | 13 |
| 27 | 8 |
| 28 | 5 |
| - | 1 |
| extra | 31 |
