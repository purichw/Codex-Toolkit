---
name: lopburi-art-and-soul-new-chat
description: Resume, review, or hand off the Lopburi Art & Soul web game in DeepXWorks/LopburiArtandSoul. Use for this project's Art Toy Home, Realistic, Lavo activities, map QA and release context. For unrelated maps and general Blender work use the relevant project instructions.
---

# Lopburi Art & Soul

## เริ่มจากสถานะที่ตรวจได้

1. ใช้ checkout ที่ผู้ใช้ระบุ ตำแหน่งหลักคือ `/Users/point/Projects/LopburiArtandSoul` ตรวจ `git remote get-url origin` และ `git status --short --branch` พร้อม `git log -1 --oneline` ก่อนแก้ แยกงานของผู้ใช้ออกจากขอบเขตของแชตนี้
2. เปิด `AGENTS.md` ที่มีผลกับพาธนั้น แล้วอ่าน `production/PROJECT.md` จาก checkout เป้าหมาย ใช้พาธทั้งหมดในตารางด้านล่างเทียบกับรากโปรเจกต์ แม้สกิลจะติดตั้งอยู่นอก repo
3. หากขอรับช่วงงานอย่างเดียว ให้สรุปสั้น ๆ ว่าโค้ดอยู่ที่ไหน รุ่นใดอยู่บนเว็บ อะไรตรวจแล้วและยังค้างอะไร ระบุส่วนที่ยังไม่ได้ยืนยัน หากมีคำสั่งงานต่อ ให้ทำภายในแชตนี้ ต้องมีชื่อแชตและขอบเขตที่ผู้ใช้อนุญาตก่อนอ่านหรือติดต่อแชตอื่น

## เลือกเอกสารตามงาน

| ขอบเขต | เจ้าของพฤติกรรมและหลักฐาน |
| --- | --- |
| หน้าแรก Art Toy `/` | `production/OLD-TOWN-ART-TOY.md`, `build.mjs`, `old-town/app.mjs` |
| กล้อง หมุด ภาพวาบ | `old-town/map.mjs`, `old-town/regions.mjs`, `old-town/life/streets.mjs`, `old-town/styles.css` |
| แสงตอนเปิดเกม | `old-town/index.html`, `old-town/atmosphere.mjs`, `old-town/life/illumination.mjs` |
| การจราจรและการบัง | `old-town/life/scene.mjs`, `traffic.mjs`, `motion.mjs` และ `paint.mjs` ในโฟลเดอร์เดียวกัน |
| งานภาพและพิกัด | `production/OLD-TOWN-PINS-AUDIT.md`, `production/ART-TOY-REVIEW.md`, `GAME_BENCHMARK.md` |
| เมืองสมจริงและ First Light | `production/skills/lopburi-art-and-soul-new-chat/references/realistic.md`, `production/realistic/CONTINUOUS.md`, `realistic/main.mjs`, `realistic/save.mjs` |
| นักเดินทาง เมืองมีชีวิต ซีซันและ QR | เลือกคู่มือรายระบบใน `production/PROJECT.md` |
| ตรวจรับและส่งรุ่น | `production/QA.md`, `production/ACCEPTANCE.md`, `production/RELEASE.md` ตามขอบเขตที่ขอ |

## รับช่วง Art Toy โดยไม่เปลี่ยนงานภาพ

- รักษาภาพเมืองที่ผู้เล่นใช้อยู่ งานเปลี่ยนสไตล์ถูกยกเลิกแล้ว พรอมป์ Native แผน Blender และชุด `ART_TOY_CITY` เป็นงานทดลอง เปิดต่อเมื่อเจ้าของขอเท่านั้น ตรวจขอบเขตเครื่องมือและสิทธิ์ก่อนขอไฟล์จากภายนอก
- เทียบ HTML หลังบิลด์กับ `old-town/edition/manifest.json` ทั้ง `city-registration` และ `city-lots` ตรวจพื้นภาพตาม `old-town/edition/terrain/terrain.json` ก่อนสรุปว่าเป็นภาพเก่าหรือภาพใหม่ ดูวิธีเทียบ 52 ไฟล์ในคู่มือ Home ชุดรีวิวในเครื่องอาจต่างจากไฟล์ผู้เล่น
- ใช้ `mountValley` บนระนาบเดียว เริ่มจากเมืองเก่า ย่อสุดต้องเต็มสี่ขอบทุกสัดส่วนจอ คงอัตราส่วนภาพและลากดูส่วนที่เกินกรอบได้ หมุดบอกทิศช่วยให้เข้าถึงครบ 14 จุดในภาพรวม เลือกหมุดหรือรายชื่อเพื่อเปิดการ์ด การซูมไม่เปิดฉากเอง
- หากภาพวาบ ให้แยกช่วงเปิดเกมก่อนแสงพร้อมออกจากการสลับไทล์ระหว่างซูม อัดตั้งแต่เฟรมแรกทั้งกลางวันและกลางคืน ตรวจโหลดช้า โหลดพลาด ยกเลิกคำสั่ง และซูมกลับไปมา รอกล้องนิ่งก่อนนับหมุด ดูคลิปทีละเฟรมรวมขอบจอกับแถบควบคุม แยกผลคำนวณ ภาพที่แสดง และการสัมผัสจริง ดูสิ่งที่ยังทำซ้ำไม่ได้ใน `production/QA.md`
- ตรวจคนเดิน รถและจักรยานกับพื้นหลังแยกกัน หยุดรอได้ตามเหตุการณ์ ตรวจจังหวะวน 32 วินาที รถชิดซ้าย คนอยู่บนทางเท้า เสาและแขนกั้นทั้งสองฝั่งอยู่ถูกชั้นตลอดขบวนผ่าน ตรวจปากสะพานทั้งสองแห่งด้วย
- ใช้หมุด Google Maps ที่ตรงชื่อ เก็บพิกัดกลุ่ม 10 และ 12 จาก Gemini เป็นค่าประมาณ แยกจากสถานที่จัดงานเดิม ทางเข้า QR และตำแหน่งวาด ตรวจทิศและระยะสัมพันธ์ตามแหล่งที่เจ้าของอนุญาต ห้ามใช้ mock แรกที่ถูกปฏิเสธ
- เมื่อมีคำสั่งแก้ภาพ ให้แยกปัญหากล้อง ไทล์ และการบังออกจากตำหนิในต้นฉบับ วาดบริเวณที่เชื่อมกันจากภาพที่อนุมัติ รักษาส่วนอื่น ตรวจรอยต่อที่ระดับซูมจริงทั้งมือถือ แท็บเล็ตและเดสก์ท็อป R01–R23 เป็นผลตรวจตามวันที่

## ตรวจให้ตรงกับงาน

```sh
# กล้องและตำแหน่งหมุด
node --test validation/art-toy.test.mjs qa/art-toy-lab/registration.test.mjs
# รถไฟ ถนน และคนเดิน
node --test validation/art-toy-traffic.test.mjs validation/art-toy-life.test.mjs validation/art-toy-benchmark.test.mjs
# ความตรงกันของรายงานเดิมกับทะเบียน 23 รายการ
node qa/art-toy-review/verify.mjs
```

เลือกเฉพาะชุดที่เกี่ยวข้อง ตรวจ `df -h .` ก่อนเก็บหลักฐานขนาดใหญ่ หากพื้นที่ไม่พอให้แยกข้อจำกัดของเครื่องออกจากข้อผิดพลาดในเกม เก็บงานของผู้ใช้ไว้ครบและทำตามกติกาการลบใน `AGENTS.md`

## ขอบเขตอื่นและการส่งรุ่น

- `/realistic/` ใช้ภาพผืนเดียว `art/world/wide.webp` แผนที่และสมุดใช้เลข 01–14 แปลงรหัสบทเฉพาะตอนอ่านเซฟเดิม ห้ามคืนหน้าเดิมหรือประกอบภาพซ้อน แยก `lopburi.realistic.city.v1` จาก `lopburi.arttoy.*` และ First Light ที่ `/remaster/realistic/first-light/` ทดสอบทั้งสองรุ่นเมื่อปรับโค้ดร่วม
- ยึดขอบเขตที่ผู้ใช้ขอสำหรับแต่ละหน้า ก่อนส่งรุ่นตรวจบัญชีผู้เขียน Git, GitHub และทีม Vercel แยกกัน ทดสอบชุดไฟล์ของ SHA ที่ส่ง ตรวจ remote, CI, deployment และ alias เป็นคนละขั้น คำสั่งเริ่มแชตไม่ให้สิทธิ์เผยแพร่
