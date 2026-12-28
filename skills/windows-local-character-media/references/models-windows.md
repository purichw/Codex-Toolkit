# รุ่นโมเดลและสเปก Windows

ข้อมูลอ้างอิงตรวจเมื่อ 28 ธันวาคม 2026 ใช้เป็นค่าตั้งต้นสำหรับวางแผน ความเข้ากันได้ขึ้นกับ GPU, ไดรเวอร์, แพ็กเกจ ComfyUI และรูปแบบน้ำหนักของรุ่นที่เลือก

## ComfyUI แบบ local

| เครื่อง | เลือกแพ็กเกจ |
|---|---|
| Windows x64 และ NVIDIA RTX | **Comfy Desktop แบบ local หรือ ComfyUI Portable ชุด NVIDIA CUDA** สำหรับรุ่นปัจจุบัน ใช้ไดรเวอร์ที่รองรับชุดที่เลือก เอกสาร Portable มีชุด CUDA แยกสำหรับการ์ดรุ่นเก่า [คู่มือ Desktop](https://docs.comfy.org/installation/desktop/install) · [คู่มือ Portable Windows](https://docs.comfy.org/installation/comfyui_portable_windows) |
| Windows x64 และ AMD Radeon | ใช้ชุด **AMD ROCm** ที่รองรับ GPU และ Windows รุ่นนั้น ตรวจตารางให้ตรงกับรุ่นแพ็กเกจและไดรเวอร์ ก่อนใช้ FP8 หรือกราฟวิดีโอ 14B ให้ทดลองกราฟ 5B หรือภาพนิ่งตามความสามารถที่ยืนยันได้ [ComfyUI System Requirements](https://docs.comfy.org/installation/system_requirements) · [ตาราง AMD ROCm บน Windows](https://rocm.docs.amd.com/projects/radeon-ryzen/en/latest/docs/compatibility/compatibilityrad/windows/windows_compatibility.html) |
| Windows x64 และ Intel Arc | ใช้ **Portable ชุด Intel** และตรวจรุ่นที่รองรับ PyTorch XPU ผลด้าน VRAM และเวลาจาก CUDA ต้องทดสอบใหม่กับเครื่องนี้ [คู่มือ Portable Windows](https://docs.comfy.org/installation/comfyui_portable_windows) |
| Windows ARM64 | เอกสาร Comfy ระบุแพ็กเกจ Windows ARM64 สำหรับเครื่องที่มี NVIDIA GPU ตรวจฮาร์ดแวร์ก่อนใช้แผนนี้ หากมีเพียง iGPU, NPU หรือ CPU ให้จัดวิดีโอเต็มรูปแบบเป็นงานที่ยังต้องหาทางรองรับ [คู่มือ Desktop](https://docs.comfy.org/installation/desktop/install) · [คู่มือ Portable Windows](https://docs.comfy.org/installation/comfyui_portable_windows) |

## ภาพนิ่งและแก้ภาพ

| งาน | ค่าตั้งต้นสำหรับทดลอง |
|---|---|
| สร้างภาพแม่ | **coyotte LUSTIFY SDXL v2.0 alpha** รุ่น `708635` ไฟล์ `lustifyv2_final_finally.fp16.safetensors` ขนาด 6.46 GB ใช้เป็น checkpoint ใน ComfyUI สร้างทีละภาพ เริ่มที่ราว 1024 px แล้วลดขนาดตามเครื่อง ผู้เผยแพร่ระบุจุดเน้นภาพสมจริงแบบ explicit และรายงานว่าบางกรณีซับซ้อนทำซ้ำยากขึ้นใน v2 [สำเนาข้อมูลรุ่น 708635](https://civarchive.com/models/573152?modelVersionId=708635) |
| อ้างอิงใบหน้าในภาพใหม่ | ใช้ `ip-adapter-plus-face_sdxl_vit-h.safetensors` คู่กับ CLIP Vision `CLIP-ViT-H-14-laion2B-s32B-b79K.safetensors` ผ่าน **ComfyUI_IPAdapter_plus** และภาพครอปจากภาพแม่ ตรวจรุ่น node กับ ComfyUI ก่อนใช้ repository อยู่ในโหมด maintenance [น้ำหนัก IP-Adapter SDXL](https://huggingface.co/h94/IP-Adapter/tree/main/sdxl_models) · [ตัวโหลดและชื่อไฟล์ที่รองรับ](https://github.com/cubiq/ComfyUI_IPAdapter_plus) |
| แก้เฉพาะจุด | **LUSTIFY v2.0 Inpainting** รุ่น `715933` ไฟล์ `lustv2-inpainting-comfy_00001_.safetensors` ขนาด 6.46 GB ใช้กราฟสำหรับ checkpoint inpainting ที่รับภาพและ mask ผ่าน `InpaintModelConditioning` แล้วนำส่วนที่แก้กลับไปประกอบบนภาพแม่ใน **Krita** [สำเนาข้อมูลรุ่น 715933](https://civitaiarchive.com/models/573152?modelVersionId=715933) · [หลักการ inpainting ใน ComfyUI](https://docs.comfy.org/tutorials/basic/inpaint) |

ตรวจที่มาและสิทธิ์ของ checkpoint และ adapter ตามหมายเลขรุ่นที่ใช้ โดยเฉพาะก่อนเทรนหรือเผยแพร่งาน ชื่อร่วมกันระหว่างบริการและ checkpoint ไม่ยืนยันว่าเป็นน้ำหนักเดียวกัน

## วิดีโอจากภาพที่อนุมัติแล้ว

| เป้าหมาย | รุ่นและองค์ประกอบ |
|---|---|
| ทดลอง I2V บนเครื่อง | ใช้เทมเพลต **Wan2.2 TI2V 5B** เปิดทางเข้าจาก `Load Image` และใช้ `wan2.2_ti2v_5B_fp16.safetensors`, `wan2.2_vae.safetensors` และ `umt5_xxl_fp8_e4m3fn_scaled.safetensors` ตามคู่มือ เริ่ม 768×448 หรือกลับแนวตามภาพ 49 เฟรมที่ 24 fps ประมาณ 2 วินาที เลือกรูปแบบ text encoder ที่ backend รองรับหากรุ่นในเทมเพลตใช้ไม่ได้ [ComfyUI Wan 5B](https://docs.comfy.org/tutorials/video/wan/wan2_2#wan2-2-ti2v-5b-hybrid-version-workflow-example) · [Wan 5B](https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B) |
| เทียบสาย 14B | เทมเพลต **Wan2.2 I2V A14B** ใช้โมเดล I2V High Noise และ Low Noise ของรุ่นเดียวกัน ป้อนภาพตั้งต้น ใช้ UMT5-XXL และ `wan_2.1_vae.safetensors` เริ่มราว 480p, 33–49 เฟรมที่ 16 fps รายการไฟล์มีทั้งคู่ FP16 และคู่ FP8 scaled ถ้าใช้ FP8 ให้เลือก `wan2.2_i2v_high_noise_14B_fp8_scaled.safetensors` และ `wan2.2_i2v_low_noise_14B_fp8_scaled.safetensors` ใน `Load Diffusion Model` ทั้งสองจุดและตรวจว่า backend รองรับ [โครง I2V 14B](https://docs.comfy.org/tutorials/video/wan/wan2_2#wan2-2-14b-i2v-image-to-video-workflow-example) · [รายการไฟล์จาก Comfy-Org](https://huggingface.co/Comfy-Org/Wan-2.2/tree/main/split_files/diffusion_models) |
| ทดลองระดับ Fully Explicit | ใช้ **FX-FeiHou Wan2.2 Remix I2V v3.0** ในกราฟ local 14B สำหรับรุ่น Remix เลือก `Wan2.2_Remix_NSFW_i2v_14b_high_lighting_fp8_e4m3fn_v3.0.safetensors` และ `Wan2.2_Remix_NSFW_i2v_14b_low_lighting_fp8_e4m3fn_v3.0.safetensors` เป็นคู่ FP8 ประมาณ 28.6 GB บนดิสก์ เมื่อ CUDA และตัวโหลดรองรับ เริ่มด้วย UMT5-XXL และ Wan 2.1 VAE ที่ตรงกับกราฟ ใช้ค่าการแบ่งช่วง High และ Low ตามรุ่น checkpoint ผู้สร้างระบุว่าปรับรุ่นสำหรับ NSFW และแสดงไลเซนส์ `other` ให้ยืนยันสิทธิ์ก่อนใช้ผลิต [หน้าผู้สร้าง](https://huggingface.co/FX-FeiHou/wan2.2-Remix?not-for-all-audiences=true) · [ไฟล์ High ต้นฉบับ](https://huggingface.co/FX-FeiHou/wan2.2-Remix/blob/main/NSFW/Wan2.2_Remix_NSFW_i2v_14b_high_lighting_fp8_e4m3fn_v3.0.safetensors) · [ไฟล์ Low ต้นฉบับ](https://huggingface.co/FX-FeiHou/wan2.2-Remix/blob/2b1fbbd771b1dfd07a321a4019b06ca1df2d45f3/NSFW/Wan2.2_Remix_NSFW_i2v_14b_low_lighting_fp8_e4m3fn_v3.0.safetensors) |
| ทางเลือกรุ่น 14B แบบบีบอัด | ทดลองคู่ **Remix I2V v3.0 GGUF Q4_K_M** รวม 19.3 GB หรือ **Q5_K_M** รวม 21.6 GB จาก BigDannyPt ใช้ ComfyUI-GGUF สำหรับ diffusion model ทั้ง High และ Low ทั้งคู่เป็นงานแปลงของผู้เผยแพร่คนละคนกับต้นฉบับ ต้องตรวจที่มา loader และผลก่อนเทียบ ขนาดบน SSD ใช้คำนวณพื้นที่จัดเก็บ ส่วน VRAM ต้องวัดตอนทำงาน [High](https://huggingface.co/BigDannyPt/Wan-2.2-Remix-GGUF/tree/main/I2V/v3.0/High) · [Low](https://huggingface.co/BigDannyPt/Wan-2.2-Remix-GGUF/tree/main/I2V/v3.0/Low) · [GGUF loader](https://github.com/city96/ComfyUI-GGUF) |

อย่าปะปนรุ่น T2V กับ I2V หรือสลับ High กับ Low การทดลอง 5B ใช้ยืนยันว่าภาพเข้าและคลิปส่งออกได้ จากนั้นจึงวัดความเหมือนและระดับเนื้อหาของรุ่นเป้าหมายจากคลิปจริง

## สเปกวางแผนสำหรับ Windows x64 และ NVIDIA RTX

| Dedicated VRAM | RAM เครื่องที่เผื่อ | SSD ว่างที่เผื่อ | ขอบเขตทดลอง |
|---|---:|---:|---|
| 6–8 GB | 32 GB | 60–100 GB | สร้างและแก้ภาพทีละใบ ตั้งแต่ 8 GB ทดลอง 5B คลิปสั้นด้วย ComfyUI offload |
| 12–16 GB | 32–64 GB | 90–130 GB | งานภาพและ 5B คลิปสั้น เริ่มทดสอบ 14B แบบ GGUF เมื่อรอบแรกผ่านและมีหน่วยความจำเหลือ |
| 24 GB ขึ้นไป | 64 GB | 120–180 GB | ช่วงที่วางแผนไว้สำหรับทดลองครบทั้งชุดรวม 14B FP8 หรือ GGUF เพิ่มความละเอียดหลังชุดร่างผ่าน |

คู่มือ ComfyUI ระบุว่า Wan 5B ใช้ VRAM 8 GB ได้ด้วย native offloading ขณะที่ตัวอย่าง CLI ของผู้สร้าง Wan ระบุ 24 GB ภายใต้การตั้งค่าของตน ช่วงในตารางเป็นงบวางแผนสำหรับเครื่อง Windows NVIDIA และพื้นที่เผื่อสำหรับแอป โมเดล แคช กับไฟล์งาน ประสิทธิภาพและความสามารถระดับ Fully Explicit ต้องวัดตาม GPU และกราฟจริง [ComfyUI Wan 5B](https://docs.comfy.org/tutorials/video/wan/wan2_2#wan2-2-ti2v-5b-hybrid-version-workflow-example) · [CLI ของผู้สร้าง Wan](https://github.com/Wan-Video/Wan2.2)
