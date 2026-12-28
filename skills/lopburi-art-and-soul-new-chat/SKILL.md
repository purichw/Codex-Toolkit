---
name: lopburi-art-and-soul-new-chat
description: Maintain and hand off the Lopburi Art & Soul web games in DeepXWorks/LopburiArtandSoul. Use for Art Toy, Realistic, First Light, Narai Palace (เที่ยววัง เก็บตรา), Home 04 palace entry and return, street seams, หมุด 01–14, หน้าเข็มทิศ, แก้ภาพ ขยายแผนที่ เพิ่มหมุด, crowd and traffic motion, save compatibility, protected builds, mobile QA, organizer readiness, project docs and releases. For unrelated maps use their own project guidance.
---

# Lopburi Art & Soul

## เริ่มจากสถานะที่ตรวจได้

1. ใช้ checkout ที่ผู้ใช้ระบุ ตำแหน่งหลักคือ `/Users/point/Projects/LopburiArtandSoul` ตรวจ `git remote get-url origin` และ `git status --short --branch` พร้อม `git log -1 --oneline` ก่อนแก้ แยกงานของผู้ใช้ออกจากขอบเขตของแชตนี้
2. เปิด `AGENTS.md` ที่มีผลกับพาธนั้น แล้วอ่าน `production/PROJECT.md` จาก checkout เป้าหมาย ใช้พาธทั้งหมดในตารางด้านล่างเทียบกับรากโปรเจกต์ แม้สกิลจะติดตั้งอยู่นอก repo
3. หากขอรับช่วงงานอย่างเดียว ให้สรุปสั้น ๆ ว่าโค้ดอยู่ที่ไหน รุ่นใดอยู่บนเว็บ อะไรตรวจแล้วและยังค้างอะไร ระบุส่วนที่ยังไม่ได้ยืนยัน หากมีคำสั่งงานต่อ ให้ทำภายในแชตนี้ ต้องมีชื่อแชตและขอบเขตที่ผู้ใช้อนุญาตก่อนอ่านหรือติดต่อแชตอื่น
4. แยกคำขออ่านเอกสาร ปรับเกม และส่งรุ่นออกจากกัน ใช้ข้อมูลแชตอื่นเมื่อเจ้าของระบุห้องและอนุญาตกิจกรรมนั้นเท่านั้น ตรวจหลักฐานใน checkout ก่อนรับผลจากคำบอกเล่า การรับช่วงไม่ให้สิทธิ์ส่งข้อความหรือเผยแพร่

## เลือกเอกสารตามงาน

| ขอบเขต | เจ้าของพฤติกรรมและหลักฐาน |
| --- | --- |
| หน้าแรก Art Toy `/` | `production/OLD-TOWN-ART-TOY.md`, `tools/build/art-toy.mjs`, `old-town/app.mjs`, `old-town/activities.mjs`, `old-town/sheet.mjs` |
| กล้อง หมุด ภาพวาบ | `old-town/map.mjs`, `old-town/camera.mjs`, `old-town/gestures.mjs`, `old-town/regions.mjs`, `old-town/life/streets.mjs`, `old-town/styles.css` |
| วัง 04 ถนนและการเดินทางข้ามหน้า | [ผังและหมุด Home](references/art-toy-map.md#palace-04) · [ฝั่งงานในวัง](references/narai-palace.md) · `old-town/palace.mjs` · `qa/palace04/block/README.md` · `production/QA.md` หัวข้อ Palace 04 |
| แสงตอนเปิดเกม | `old-town/index.html`, `old-town/atmosphere.mjs`, `old-town/life/illumination.mjs`, `old-town/life/light-density.mjs` |
| การจราจรและการบัง | `old-town/life/scene.mjs`, `districts.mjs`, `traffic.mjs`, `motion.mjs`, `track.mjs`, `crossing.mjs` และ `paint.mjs` ในโฟลเดอร์เดียวกัน และ `production/ART-TOY-POPULATION.md` |
| งานภาพและพิกัด | `production/OLD-TOWN-PINS-AUDIT.md`, `production/ART-TOY-REVIEW.md`, `GAME_BENCHMARK.md` |
| เมืองสมจริงและ First Light | [วิธีตรวจเมืองสมจริง](references/realistic.md), `production/realistic/CONTINUOUS.md`, `realistic/main.mjs`, `realistic/game.mjs`, `realistic/persistence.mjs` |
| เที่ยววัง เก็บตรา `/narai-palace/` | [คู่มือสกิล Narai](references/narai-palace.md), `docs/narai-handoff.md`, `docs/progress.md` และ `docs/narai-results.csv` |
| หน้าเข็มทิศและการเปิดลิงก์ | `production/OPENING.md`, `tools/build/opening.mjs` และ `old-town/loading/entry.mjs` ใช้ร่วมสามเกม |
| การป้องกันซอร์ส | `production/RELEASE.md`, `tools/build/protect.mjs`, `tools/build/public-policy.mjs` และ `qa/refactor/protected.mjs` |
| บิลด์ร่วมและ refactor | `tools/build/plan.mjs`, `production/REFACTOR-PLAN.md`, `production/REFACTOR-RESULTS.md` และ `qa/refactor/README.md` |
| ทะเบียนและเมืองถัดไป | `worlds/lopburi/places.mjs`, `worlds/lopburi/descriptor.mjs` และ `tools/worlds/review.mjs` |
| นักเดินทาง เมืองมีชีวิต ซีซันและ QR | เลือกคู่มือรายระบบใน `production/PROJECT.md` |
| ตรวจรับและส่งรุ่น | `production/QA.md`, `production/ACCEPTANCE.md`, `production/RELEASE.md` ตามขอบเขตที่ขอ |

## เมื่อแก้โครงสร้างร่วมกัน

- ล็อก SHA และบิลด์สะอาดแยกจากงานค้าง ระบุผู้ใช้แต่ละโมดูลและผลที่ต้องคงเดิมก่อนลงมือ สำหรับงานหลายขั้นเปิด `production/REFACTOR-MASTER-PROMPT.md` เป็นตัวอย่าง แสดงแผนที่ระบุไฟล์ ลำดับ ความเสี่ยง วิธีตรวจ และจุดย้อนกลับตามงานจริง
- `npm start -- --no-browser --port 8181` เปิดพรีวิวอ่านโค้ดได้จาก `qa/images/previews/port-8181/` ส่วน `npm run build -- --out qa/images/<new-folder>` สร้างผลลัพธ์ป้องกันซอร์สในพาธใหม่ ใช้ `npm run qa:compare` ตามคู่มือ โหมดปกติตรวจทุกไบต์ ตัวเลือก `--refactor` อนุญาตเฉพาะ 26 พาธของงานเทียบ cc41da6 เดิม ห้ามใช้เป็นข้อยกเว้นของการแก้ครั้งต่อไป
- ใช้ `npm ci` เมื่อตั้ง checkout ใหม่ เปิดหน้าเกมจากผลบิลด์ครบชุด เข็มทิศใช้ไฟล์ร่วมใน `old-town/loading/` รอเฉพาะเกมที่เลือก ตรวจ CSS ฟอนต์ ภาพที่ถอดรหัสและการแตะจริงก่อนปิดงาน ลองเข้าตรง รีโหลด หมุนจอ ใช้แคชอุ่นและโหลดพลาด ใช้ `qa/refactor/game-openings.mjs` ทวนการเปลี่ยนเกมทั้งหกทิศทางเมื่อแก้ส่วนร่วม ตรวจจังหวะส่งภาพจาก Worker และทางสำรอง วงทองอิงเปอร์เซ็นต์ ส่วนดาวบนแถว 14 จุดอิงตำแหน่งทัวร์เมือง
- เมื่อเปลี่ยนบิลด์ เทียบรายการสาธารณะก่อนและหลังแปลงจากต้นทางเดียวกัน รักษาสัญญาโมดูล ข้อมูลสาธิตที่ล็อกไว้และสัญญาอนุญาต ตรวจ `?debug=1` และ `?qa=1` บนผลเผยแพร่ แยกกุญแจ การอนุมัติและข้อมูลผู้เล่นออกจากไฟล์ดาวน์โหลดเสมอ
- งานที่ต้องคงพฤติกรรมให้เทียบฐานเดิมทุกขั้น เก็บภาพเต็มกับคำสั่งวาดที่เวลา กล้อง เซฟและระดับภาพตรงกัน ตรวจผลจริงแยกจาก debug หากภาพต่างให้เก็บรอบแรกและตรวจซ้ำต้นฉบับ ห้ามแก้ค่าคลาดเคลื่อนหรือบันทึกภาพที่แก้เป็นฐานใหม่
- หมุดบนภาพ รหัสบท จุดยืน พิกัดสำรวจและจุด QR เป็นคนละค่า คงสถานะกลุ่ม 10 และ 12 เมื่อรับข้อเสนอจาก Studio ตรวจเฉพาะไฟล์ที่อนุญาตในเครื่อง การผ่านตัวตรวจยังต้องตรวจสถานที่ ภาพ ทางเดิน เกมและผลต่อเซฟก่อนเพิ่มจริง

## รับช่วง Art Toy โดยไม่เปลี่ยนงานภาพ

- **ทุกครั้งที่แก้หรือขยายแผนที่ Art Toy** อ่าน [วิธีแก้และขยายเมือง](references/art-toy-map.md) ก่อนลงมือ เลือกหัวข้อตามอาการและขอบเขต ใช้ไฟล์อ้างอิงข้างสกิลนี้ ถ้าข้อมูลต่างกันให้ยึดฉบับใน checkout ที่กำลังแก้ งานตรวจอย่างเดียวให้รายงานสิ่งที่พบ
- ระบุต้นฉบับและรุ่นที่ผู้เล่นเห็น เก็บภาพก่อนแก้ที่ทำซ้ำได้ ตรวจพื้นที่ต่อเนื่องให้ไกลกว่ากรอบที่แจ้ง แล้วแก้เฉพาะสาเหตุในขอบเขตที่อนุญาต แยกพื้นภาพ การโหลด การเคลื่อนไหว การบัง และแสงก่อนตัดสินใจวาดใหม่
- เมื่อเพิ่มถนน ร้าน หรือย่าน ให้ไล่จากทางเข้าพื้นที่เดิมผ่านรอยต่อไปถึงปลายทางแล้วกลับ ตรวจพื้นกับวัตถุเคลื่อนไหวในกล้องเดียวกัน รักษารหัสและเซฟเดิม ตรวจชุดภาพหลังบิลด์พร้อมหลักฐานมุมเดิมเทียบก่อนและหลัง
- รักษา Art Direction ที่ผู้เล่นใช้อยู่ บล็อกวัง 04 จาก `dd2201f` อยู่ในเกมจริง ใช้ Blender สำหรับตรวจการวางภาพในขั้นผลิตเท่านั้น แผนรื้อทั้งเมือง พรอมป์ Native และ `ART_TOY_CITY` ยังเป็นงานทดลอง ตรวจขอบเขตและสิทธิ์ก่อนขอไฟล์ภายนอก
- เทียบ HTML หลังบิลด์กับ `old-town/edition/manifest.json` ทั้ง `city-registration` และ `city-lots` ตรวจพื้นภาพตาม `old-town/edition/terrain/terrain.json` ก่อนสรุปว่าเป็นภาพเก่าหรือภาพใหม่ ดูวิธีเทียบ 52 ไฟล์ในคู่มือ Home ชุดรีวิวในเครื่องอาจต่างจากไฟล์ผู้เล่น
- ใช้ `mountValley` บนระนาบเดียว เริ่มจากเมืองเก่า ย่อสุดต้องเต็มสี่ขอบ คงสัดส่วนและลากไปยังส่วนที่เหลือได้ ตรวจระยะหมุด Home 30 CSS px จากจุดยึดและพื้นที่กด 44 × 44 CSS px ซ่อนทั้งชุดเมื่อชนขอบ ปุ่มควบคุม หรือหมุดที่วางก่อน กดหมุด 04 เพื่อเข้าวัง ส่วนรายชื่อเปิดการ์ดได้ครบ 14 แห่ง การซูมเองไม่เปลี่ยนหน้า
- หากภาพวาบ ให้แยกช่วงเปิดเกมก่อนแสงพร้อมออกจากการสลับไทล์ระหว่างซูม อัดตั้งแต่เฟรมแรกทั้งกลางวันและกลางคืน ตรวจโหลดช้า โหลดพลาด ยกเลิกคำสั่ง และซูมกลับไปมา รอกล้องนิ่งก่อนนับหมุด ดูคลิปทีละเฟรมรวมขอบจอกับแถบควบคุม แยกผลคำนวณ ภาพที่แสดง และการสัมผัสจริง ดูสิ่งที่ยังทำซ้ำไม่ได้ใน `production/QA.md`
- ตรวจคนเดิน รถและจักรยานกับพื้นหลังแยกกัน หยุดรอได้ตามเหตุการณ์ ตรวจคาบจราจร 256 วินาทีและรถไฟ 32 วินาที รถชิดซ้าย คนอยู่บนทางเท้า เสาและแขนกั้นทั้งสองฝั่งอยู่ถูกชั้นตลอดขบวนผ่าน ตรวจปากสะพานทั้งสองแห่งด้วย
- ใช้หมุด Google Maps ที่ตรงชื่อ เก็บพิกัดกลุ่ม 10 และ 12 จาก Gemini เป็นค่าประมาณ แยกจากสถานที่จัดงานเดิม ทางเข้า QR และตำแหน่งวาด ตรวจทิศและระยะสัมพันธ์ตามแหล่งที่เจ้าของอนุญาต ห้ามใช้ mock แรกที่ถูกปฏิเสธ
- ใช้ภาพต้นฉบับที่อนุมัติ วาดพื้นผิวที่สัมพันธ์กันให้จบในบริเวณเดียว ส่งออกทุกระดับที่ได้รับผลจากต้นทางเดียวกัน ให้บิลด์เลือกภาพเดียวต่อ URL และตรวจว่าไฟล์เก่าไม่ถูกนำมาวาดซ้ำ ตรวจรอยต่อที่ระดับซูมจริงทั้งมือถือ แท็บเล็ตและเดสก์ท็อป R01–R23 เป็นผลตรวจตามวันที่

## ตรวจให้ตรงกับงาน

```sh
# กล้องและตำแหน่งหมุด
node --test validation/art-toy.test.mjs qa/art-toy-lab/registration.test.mjs
# ผังร่วม ประตู กล้อง และร้านตัวอย่าง
node --test validation/narai-camera.test.mjs validation/narai-directory.test.mjs validation/narai-festival.test.mjs
# รถไฟ ถนน และคนเดิน
node --test validation/art-toy-traffic.test.mjs validation/art-toy-life.test.mjs validation/art-toy-benchmark.test.mjs
# เทียบพื้นภาพกับผลบิลด์ของงานนี้จาก dist/ ใช้ ART_TOY_BUILD เมื่อผลบิลด์อยู่ที่อื่น
node qa/art-toy-ground.mjs
# ภาพหลังบีบอัดของวัง ต้องมี runtime ตาม qa/palace04/block/README.md และระบุรากบิลด์ที่มีอยู่
node qa/palace04/block/verify-player.mjs "${ART_TOY_BUILD:-dist}"
# ความตรงกันของรายงานเดิมกับทะเบียน 23 รายการ
node qa/art-toy-review/verify.mjs
# ใช้ตามส่วนที่เปลี่ยน
node --test validation/art-toy-loading.test.mjs validation/source-protection.test.mjs
node --test validation/realistic-continuous.test.mjs validation/realistic-detail.test.mjs validation/realistic-lights.test.mjs
node --test validation/narai-*.test.mjs
```

เลือกเฉพาะชุดที่เกี่ยวข้อง ตรวจ `df -h .` ก่อนเก็บหลักฐานขนาดใหญ่ หากพื้นที่ไม่พอให้แยกข้อจำกัดของเครื่องออกจากข้อผิดพลาดในเกม เก็บงานของผู้ใช้ไว้ครบและทำตามกติกาการลบใน `AGENTS.md`

ระบุ SHA พร้อมส่วนที่ยังไม่ commit โหมดพรีวิวหรือชุดเผยแพร่ URL อุปกรณ์ เบราว์เซอร์ ขนาดพื้นที่เกม วิธีป้อนคำสั่ง และพาธหลักฐาน การทดสอบกรอบจำลองบน iPhone กับการหมุนเครื่องจริง การส่งเหตุการณ์กับการใช้นิ้ว และอัตรา callback กับเฟรมภาพเกมต้องรายงานแยกกัน ยืนยันเฉพาะสิ่งที่วัดได้ ยกข้อค้างจาก `production/QA.md` มาตรวจเมื่อเกี่ยวข้อง

## ขอบเขตอื่นและการส่งรุ่น

- `/realistic/` ยึดผัง `art/world/wide.webp` และเปิดจากภาพเริ่มต้นตามจอ เกมบันทึก `lopburi-art-trails-v1` ตามรหัสบท อ่าน `lopburi.realistic.city.v1` เป็นสมุดภาพเสริมเท่านั้น แยกจาก `lopburi.arttoy.*` และ First Light ที่ `/remaster/realistic/first-light/` ตรวจทั้งสองรุ่นเมื่อปรับโค้ดร่วม
- ถ้าขอเฉพาะเอกสารและ push ตรวจไฟล์ที่เลือก ลิงก์ คำสั่ง และผลตรวจสกิล เทียบ SHA สาขาปลายทางกับเครื่องและดู CI แยกจากสถานะเว็บ ตรวจการปล่อยอัตโนมัติก่อนส่ง ห้ามสั่ง deploy เพิ่มเอง เก็บบันทึกการตรวจที่มีรุ่นกำกับไว้ แยกหลักฐานชั่วคราวที่เจ้าของอนุมัติให้ลบออกจากต้นฉบับใน `qa/images/`
- เมื่ออัปเดตวิธีทำงานของโปรเจกต์ตามคำขอ ให้เทียบคู่มือหลักกับ `AGENTS.md` และสำเนาสกิลทั้งใน `production/skills/` กับเครื่องที่ติดตั้ง ใช้ `quick_validate.py` ของ skill-creator และตรวจความตรงกันทั้งโฟลเดอร์ รวม references และ agents/openai.yaml
- ยึดขอบเขตที่ผู้ใช้ขอสำหรับแต่ละหน้า ก่อนส่งรุ่นตรวจบัญชีผู้เขียน Git, GitHub และทีม Vercel แยกกัน ทดสอบชุดไฟล์ของ SHA ที่ส่ง ตรวจ remote, CI, deployment และ alias เป็นคนละขั้น คำสั่งเริ่มแชตไม่ให้สิทธิ์เผยแพร่
