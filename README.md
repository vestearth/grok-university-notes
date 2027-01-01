# Grok University Notes

โน้ตสรุปสำหรับคนที่อยากใช้ AI ทำงานจริง และสำหรับคนที่อยากดึงข้อมูลไปแสดงใน UI ของตัวเอง

ชุดนี้สรุปจาก Grok University 22 รายการ อ่านครั้งแรกเมื่อ 13 ธันวาคม 2026 จากบทความ บทเรียนข้อความ หรือ Session notes ของผู้สอน รอบ 31 ธันวาคม 2026 ถึง 1 มกราคม 2027 อ่านซ้ำบางรายการ Directing Agents และ Introduction to Grok Bot ยังเปิดหน้าผลสอบแล้วเห็น 10/10 ส่วน AI Foundations คอร์สขึ้น Completed และหน้าผลสอบในรอบ 31 ธันวาคม 2026 แสดง 10/10 ยังไม่ได้ดูบันทึกวิดีโอเต็ม และยังไม่ได้ขอ badge

นี่เป็นโน้ตส่วนตัวเพื่อการแบ่งปัน ไม่ใช่คอร์สทางการ และไม่ใช่เอกสารของ SpaceXSI อ่านต้นทางได้ที่ [Grok University Catalog](https://learn.grok.com/catalog)

## สำหรับคนอ่าน

- หน้าอ่าน: [https://vestearth.github.io/grok-university-notes/](https://vestearth.github.io/grok-university-notes/)
- [สรุปที่ใช้กับงานจริง](overview.html)
- [สารบัญ 22 รายการ](catalog.html)

## สำหรับ UI ของคุณเอง

ดึงไฟล์เหล่านี้ไปแสดงในแอป เว็บ หรือเอเจนต์ได้

- สารบัญแบบย่อ: [data/catalog.json](https://vestearth.github.io/grok-university-notes/data/catalog.json)
- โน้ตเต็มพร้อมสาระสำคัญ: [data/notes.json](https://vestearth.github.io/grok-university-notes/data/notes.json)
- รายการสำหรับเอเจนต์: [llms.txt](https://vestearth.github.io/grok-university-notes/llms.txt)
- Markdown รายไฟล์ เช่น [notes/ai-foundations.md](https://vestearth.github.io/grok-university-notes/notes/ai-foundations.md)

ลำดับที่แนะนำคืออ่าน `catalog.json` ก่อน ถ้าต้องการทั้งชุดให้ใช้ `notes.json` ถ้าต้องการทีละเรื่องให้ดึง Markdown ของรายการนั้น

ชุดนี้ยังไม่ใช่ MCP server เพราะเผยแพร่เป็นไฟล์นิ่งบน GitHub Pages

## ขอบเขต

- เก็บเฉพาะสาระที่นำไปใช้ได้ พร้อมขอบเขตที่อ่านและลิงก์ต้นทาง
- ไม่ใส่บันทึกภายในทีม งานบริษัท หรือข้อเสนอทดลองที่ยังไม่ได้เริ่ม
- ตัวเลขจากเดโมในคอร์สถือเป็นตัวอย่างของบทเรียน ไม่ใช่ราคาหรือผลรับประกัน

## สร้างหน้าเว็บใหม่

หลังแก้ไฟล์ Markdown ให้รัน:

```bash
python3 scripts/build_site.py
```

## สถานะ

ตรวจแคตตาล็อกซ้ำเมื่อ 31 ธันวาคม 2026 แล้วยังมี 22 รายการชุดเดิม บนบัญชีที่เข้าเรียนเมื่อ 1 มกราคม 2027 แดชบอร์ดขึ้น Completed 8 รายการ สรุปรอบนี้อยู่ใน [overview.md](overview.md) ถ้าคอร์สเปลี่ยน ให้ยึดหน้าทางการเป็นหลัก
