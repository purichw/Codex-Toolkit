# Lopburi Art & Soul · รับช่วงงาน /realistic/

อ่าน `AGENTS.md` และ `production/realistic/CONTINUOUS.md` จากราก checkout ก่อนเริ่ม ตรวจรุ่นบนเว็บกับ Git แยกกัน

- เกมหลักใช้ `realistic/index.html`, `realistic/main.mjs` และ `realistic/save.mjs` ภายใต้ `/realistic/` ลิงก์เก่าและโหมดสำรวจต้องไม่คืนเกมเดิม ดูการประกอบใน `build.mjs` และ `production/realistic/public.mjs`
- First Light เป็นรุ่นทดลองแยกที่ `/remaster/realistic/first-light/` ต้นฉบับอยู่ใน `production/realistic/first-light/` หลังแก้ใช้ `node production/realistic/first-light/release.mjs --sync-code` เฉพาะเมื่อเจ้าของให้ปรับรุ่นทดลองด้วย
- ผังที่ยืนยันคือ `art/world/wide.webp` 1536 × 1024 เมืองเดียวตลอดการซูมและเดินทาง เก็บความละเอียดตรอกซอย กำแพง ราง ทางเข้าสถานีและทุ่งเดิม ปรับเฉพาะพิกัดและการเคลื่อนไหวที่คลาดภาพ ห้ามซ้อนแผ่นภาพพื้น อาคาร หรือใช้ภาพสมุดเป็นแผนที่
- ตรวจ `routes.js` และ `city-map.mjs` ในต้นฉบับ First Light ทั้งสองหน้าใช้ร่วมกัน หมุดและจุดยืนเป็นคนละพิกัด สถานีอยู่เหนือพระปรางค์ในภาพ หมุดจริงกับทิศบนภาพไม่ตรงกันทั้งหมด ถ้าต้องตรวจที่ตั้งจริง ใช้ทะเบียนและหลักฐานใน `production/realistic/SOURCES.md`
- เกมหลักเขียน `lopburi.realistic.city.v1` อ่านเซฟเดิมเมื่อยังไม่มีสมุด ใช้ `remaster/realistic/places.mjs` แปลงรหัสบทเป็นเลขหมุด ตรวจสถานีบท 9 → หมุด 08 ห้ามเขียนเซฟเก่า First Light ใช้ `lopburi.realistic.first-light.local.v1` ส่วน Art Toy และ QR เก็บแยกตามเดิม
- รัน `node production/realistic/first-light/release.mjs` ตรวจ 182 คู่ สะพานสองแห่งและรถไฟครบ 56 วินาที ตรวจ 08 ↔ 14 ใน Chrome ปกติทั้งมือถือจำลอง แท็บเล็ต และเดสก์ท็อป เทียบภาพปิดหมุดกับต้นฉบับ
- เมื่อได้รับคำสั่งส่งรุ่น ให้ใช้ `production/RELEASE.md` ตรวจบัญชีและเจ้าของก่อนเขียน แยกไฟล์ค้างของงานอื่น ทดสอบชุดที่จะส่ง ตรวจ SHA และไฟล์บนโดเมนหลังเผยแพร่
