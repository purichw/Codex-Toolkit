# Lopburi Art & Soul · รับช่วงงาน /realistic/

อ่าน `AGENTS.md` และ `production/realistic/CONTINUOUS.md` จากราก checkout ก่อนเริ่ม ตรวจรุ่นบนเว็บกับ Git แยกกัน

- เกมหลักเปิด `realistic/index.html` → `realistic/main.mjs` → `realistic/game.mjs` รวม XP ภารกิจ ฟิล์ม และสมุดเดินทาง ลิงก์เก่าและโหมดสำรวจต้องไม่คืนเกมเดิม ดูการประกอบใน `tools/build/realistic.mjs` และ `production/realistic/public.mjs` ตัว `shared.mjs` รวมเฉพาะหกแหล่งที่ระบุ
- First Light เป็นรุ่นทดลองแยกที่ `/remaster/realistic/first-light/` ต้นฉบับอยู่ใน `production/realistic/first-light/` หลังแก้ใช้ `node production/realistic/first-light/release.mjs --sync-code` เฉพาะเมื่อเจ้าของให้ปรับรุ่นทดลองด้วย
- ผังที่ยืนยันคือ `art/world/wide.webp` 1536 × 1024 เมืองเดียวตลอดการซูมและเดินทาง เก็บความละเอียดตรอกซอย กำแพง ราง ทางเข้าสถานีและทุ่งเดิม ปรับเฉพาะพิกัดและการเคลื่อนไหวที่คลาดภาพ ห้ามซ้อนแผ่นภาพพื้น อาคาร หรือใช้ภาพสมุดเป็นแผนที่
- ใช้ `realistic/camera.mjs` กับ `gestures.mjs` ตรวจกล้องและอินพุตของเกมหลัก ดู `scene.mjs`, `routes.mjs`, `streets.mjs`, `actors.mjs` และ `city-map.mjs` ในโฟลเดอร์เดียวกัน แยกหมุดกับจุดยืน แยกเวลาเมืองจากเวลาเดินทางที่หยุดรอรถ เก็บข้อมูลเปลี่ยนพาหนะตามเส้นทางแล้วฉายใหม่ด้วยกล้องปัจจุบัน ตรวจจุดโคมที่ `remaster/realistic/campaign-fixtures.mjs` ทิศบนภาพกับพิกัดจริงต่างกันบางคู่ ดู `production/realistic/SOURCES.md`
- เกมหลักอ่านและเขียน `lopburi-art-trails-v1` ด้วยรหัสบท เช่น สถานีบท 9 → หมุด 08 เปิด `lopburi.realistic.city.v1` เป็นสมุดภาพเสริม ห้ามให้ XP จากการดูภาพ ห้ามเขียนทับเซฟ First Light, Art Toy หรือ Passport/QR
- ตรวจ `realistic/save.mjs`, `persistence.mjs` และ `journal.mjs` ด้วยเซฟจำลอง ใช้ `qa/refactor/saves.mjs` และ `play.mjs` ตาม `qa/refactor/README.md` กรณีสองแท็บเดินทางไปคนละจุดต้องรักษาเซฟแรกและเตือนแท็บที่เขียนช้า ตรวจเปิดใหม่กับเปลี่ยนเสียงอีกแท็บด้วย คีย์ First Light คือ `lopburi.realistic.first-light.local.v1`
- รัน `node --test validation/realistic-continuous.test.mjs` ตรวจ 182 คู่ เซฟทุกช่วง และวงรอบรถไฟ 56 วินาที ใช้ Chrome ปกติตรวจการรับ XP การฉายซ้ำ การข้ามราง และจุดบังตามเส้น 08 ↔ 14 บนมือถือจำลอง แท็บเล็ต และเดสก์ท็อป
- เมื่อได้รับคำสั่งส่งรุ่น ให้ใช้ `production/RELEASE.md` ตรวจบัญชีและเจ้าของก่อนเขียน แยกไฟล์ค้างของงานอื่น ทดสอบชุดที่จะส่ง ตรวจ SHA และไฟล์บนโดเมนหลังเผยแพร่
