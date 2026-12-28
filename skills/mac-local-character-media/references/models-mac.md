# รุ่นโมเดลและสเปก Mac

ข้อมูลอ้างอิงตรวจเมื่อ 28 ธันวาคม 2026 ใช้เป็นค่าตั้งต้นสำหรับวางแผน รุ่นแอป รูปแบบน้ำหนัก และพฤติกรรมบนเครื่องจริงอาจเปลี่ยนได้

## ภาพนิ่ง

| งาน | ค่าตั้งต้นสำหรับทดลอง | หลักฐานและข้อจำกัด |
|---|---|---|
| สร้างตัวละคร | **coyotte LUSTIFY SDXL v2.0 alpha** รุ่น `708635` ไฟล์ `lustifyv2_final_finally.fp16.safetensors` ขนาด 6.46 GB ใช้ Draw Things แบบ local เริ่มสร้างทีละภาพที่ราว 1024 px ถ้า RAM น้อยให้ลดขนาดทดลองก่อน | คำอธิบายระบุจุดเน้นสื่อ explicit แบบสมจริง ผู้สร้างรายงานว่ากรณีซับซ้อนบางแบบทำซ้ำยากขึ้นใน v2 [สำเนาข้อมูลรุ่น 708635](https://civarchive.com/models/573152?modelVersionId=708635) · [คู่มือนำเข้าโมเดล Draw Things](https://docs.drawthings.ai/documentation/documentation/2.models/) |
| อ้างอิงใบหน้าในภาพใหม่ | **IP Adapter Plus Face (SDXL Base)** ใน Draw Things รับภาพครอปใบหน้าของตัวละครจากภาพแม่ | ช่วยใส่เงื่อนไขจากภาพใบหน้า ต้องตรวจความเหมือนเมื่อเปลี่ยนมุม แสง หรือสีหน้า [รายการโมเดลควบคุมใน Draw Things](https://github.com/drawthingsai/draw-things-community/blob/main/Libraries/ModelZoo/Sources/ControlNetZoo.swift#L1724) |
| แก้ภาพด้วย mask | **LUSTIFY v2.0 Inpainting** รุ่น `715933` ไฟล์ `lustv2-inpainting-comfy_00001_.safetensors` ขนาด 6.46 GB ใช้กราฟ inpainting ใน ComfyUI แบบ local และประกอบใน Krita | เลือกกราฟที่รองรับ checkpoint inpainting โดยเฉพาะ เก็บภาพแม่ไว้ชั้นล่างและใช้ส่วนที่แก้เฉพาะใน mask [สำเนาข้อมูลรุ่น 715933](https://civitaiarchive.com/models/573152?modelVersionId=715933) · [หลักการ inpainting ใน ComfyUI](https://docs.comfy.org/tutorials/basic/inpaint) |

รุ่นของ `coyotte` ในตารางเป็น checkpoint ตามหมายเลขรุ่นข้างต้น ให้ตรวจไลเซนส์และสิทธิ์ของรุ่นที่จะดาวน์โหลด โดยเฉพาะก่อนเทรนหรือเผยแพร่งาน การใช้ชื่อ Lustify ร่วมกันไม่ได้ยืนยันว่าเป็นน้ำหนักเดียวกับบริการ Venice

## วิดีโอ

| เป้าหมาย | รุ่นและชุดตั้งค่าทดลอง | หลักฐานและข้อจำกัด |
|---|---|---|
| ตรวจเส้นทาง I2V บน Mac | **Wan 2.2 TI2V 5B (8-bit)** ใน Draw Things ไฟล์ `wan_v2.2_5b_ti2v_q8p.ckpt` และโมเดลประกอบจาก preset ของแอป เริ่ม 768×448 หรือกลับแนวตามภาพ 49 เฟรมที่ 24 fps ประมาณ 2 วินาที | ใช้ตรวจการรับภาพ การสร้างคลิป และการส่งออก มีรายงาน VAE crash บางชุด macOS และ build ความสามารถระดับ Fully Explicit ยังต้องทดสอบ [รายการโมเดล](https://github.com/drawthingsai/draw-things-community/blob/main/Libraries/ModelZoo/Sources/ModelZoo.swift#L1880-L1972) · [Wan 5B](https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B) · [รายงาน #138](https://github.com/drawthingsai/draw-things-community/issues/138) |
| เทียบโมเดล 14B ใน Draw Things | **Wan 2.2 I2V A14B (6-bit, SVDQuant)** จับคู่ High Noise เป็น base กับ Low Noise เป็น refiner ใน quantization เดียวกัน เริ่มราว 480p, 33–49 เฟรมที่ 16 fps ประมาณ 2–3 วินาที | คู่เดิมช่วยให้ควบคุมตัวแปรเวลาเทียบผล มีรายงานภาพแตกสำหรับบางชุดตั้งค่า การจับคู่ quantization ต้องตรวจผลอีกครั้งบนเครื่องจริง [Wan A14B](https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B) · [รายการโมเดล](https://github.com/drawthingsai/draw-things-community/blob/main/Libraries/ModelZoo/Sources/ModelZoo.swift#L1880-L1972) · [รายงาน #172](https://github.com/drawthingsai/draw-things-community/issues/172) |
| ทดสอบรุ่นที่ปรับให้รองรับ NSFW | **FX-FeiHou Wan2.2 Remix I2V v3.0** ใน ComfyUI แบบ local ใช้ `ComfyUI-GGUF` โหลดคู่ `wan22RemixT2VI2V_i2vHighV30-Q5_K_M.gguf` และ `wan22RemixT2VI2V_i2vLowV30-Q5_K_M.gguf` รวม 21.6 GB สำหรับน้ำหนักทั้งคู่ ใช้ UMT5-XXL ในรูปแบบที่ loader รองรับและ `wan_2.1_vae.safetensors` ตามโครง Wan 14B | ผู้สร้างระบุว่าปรับรุ่นนี้สำหรับ NSFW ส่วนไฟล์ GGUF เป็นงานแปลงจากอีกผู้เผยแพร่ ตรวจที่มา ไลเซนส์ `other` ของ Remix ความเข้ากันได้กับ MPS และผลจริงก่อนเลือกเป็นรุ่นผลิต [หน้าผู้สร้าง](https://huggingface.co/FX-FeiHou/wan2.2-Remix?not-for-all-audiences=true) · [High](https://huggingface.co/BigDannyPt/Wan-2.2-Remix-GGUF/tree/main/I2V/v3.0/High) · [Low](https://huggingface.co/BigDannyPt/Wan-2.2-Remix-GGUF/tree/main/I2V/v3.0/Low) · [GGUF loader](https://github.com/city96/ComfyUI-GGUF) · [UMT5-XXL GGUF](https://huggingface.co/city96/umt5-xxl-encoder-gguf/tree/main) · [โครง Wan I2V](https://docs.comfy.org/tutorials/video/wan/wan2_2#wan2-2-14b-i2v-image-to-video-workflow-example) |

ใช้ภาพนิ่งที่อนุมัติแล้วเป็นภาพตั้งต้นทุกครั้ง และยึดอัตราเฟรมของ preset เมื่อประเมินความยาว ต้นทาง Wan ใช้จำนวนเฟรมรูปแบบ `4n+1` สำหรับการทดลองเริ่มจากเฟรมและความละเอียดต่ำ แล้วเพิ่มทีละตัวหลังตรวจไฟล์ส่งออกแล้ว [ต้นทาง Wan](https://github.com/Wan-Video/Wan2.2/blob/main/generate.py)

ถ้า Draw Things 5B มีปัญหาที่ encode หรือ decode ให้ตรวจเวอร์ชันแอปและรอบทดลองสั้นก่อนพิจารณา **MLX-Gen** กับ `AbstractFramework/wan2.2-ti2v-5b-diffusers-8bit` ซึ่งมีเส้นทาง Apple Silicon แบบ local เช่นกัน สำหรับ ComfyUI บน Mac ใช้ backend MPS และตรวจรูปแบบน้ำหนักกับ loader ของแต่ละส่วน เทมเพลต FP8 ที่ใช้ได้บน CUDA อาจต้องเปลี่ยนรูปแบบหรือตัวโหลด [MLX-Gen Wan](https://github.com/lpalbou/mlx-gen/blob/main/docs/wan-video.md) · [ComfyUI บน Apple Silicon](https://docs.comfy.org/installation/system_requirements) · [รายงาน FP8 บน MPS](https://github.com/Comfy-Org/workflow_templates/issues/754)

## สเปกสำหรับวางแผน

| Unified memory ของ Apple Silicon | SSD ว่างที่เผื่อ | ขอบเขตทดลอง |
|---|---:|---|
| 8–16 GB | 30–50 GB | สร้างและแก้ภาพทีละใบ ลดความละเอียดตาม memory pressure วิดีโอเป็นการลองความเข้ากันได้ |
| 24–36 GB | 60–100 GB | งานภาพและคลิปสั้น 5B ที่ราว 480p |
| 48 GB | 100–150 GB | เทียบ A14B แบบ 6-bit ใน Draw Things หลังรอบคลิปสั้นผ่าน |
| 64 GB ขึ้นไป | 120–160 GB | เกณฑ์วางแผนสำหรับทดลองทั้งชุด รวม Remix 14B แบบ GGUF แคชและคลิปหลายรอบ |

ตัวเลขเป็นงบเผื่อสำหรับทดสอบ ผลจริงขึ้นกับรุ่นชิป backend จำนวนเฟรม ความละเอียด และ build ของ macOS กับแอป ตัวเลข VRAM ของผู้สร้าง Wan และผลบน M5 iPad 16 GiB ของ Draw Things เป็นการวัดบนฮาร์ดแวร์เฉพาะ จึงใช้ประกอบการตัดสินใจตามเครื่อง [ผลทดสอบของ Draw Things](https://releases.drawthings.ai/p/metal-flashattention-v25-w-neural) · [ข้อกำหนด Draw Things บน App Store](https://apps.apple.com/us/app/draw-things-offline-ai-art/id6444050820)
