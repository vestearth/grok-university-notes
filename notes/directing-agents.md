# Directing Agents

**สาย:** Grok Build  
**ขอบเขตที่อ่าน:** อ่านครบ 12 บท และผ่าน quiz 10/10 เมื่อ 1 ม.ค. 2027

## สาระสำคัญ

- ส่งไฟล์หรือผลเทสต์ที่จำเป็นแทนให้ agent ค้นทั้ง repo
- เลือก pipeline สำหรับงานที่ต้องรอผลก่อนหน้า และใช้ coordinator กับงานที่แยกเจ้าของและ interface ได้
- Multitask ของ Grok Build ใช้ checkout ร่วมเป็นค่าเริ่มต้น พอมีโอกาสแก้ไฟล์ชนกันให้แยก worktree และตรวจผลรวม

- เมื่อ context โต ให้ย้ายที่ checkpoint พร้อม root cause ที่ยืนยันแล้วและแผนปัจจุบัน ไม่เอางานครั้งเดียวมาทำเป็น skill และทดสอบ skill ก่อนแชร์ใน repo



## Sources

- [หน้าคอร์ส](https://learn.grok.com/courses/directing-agents)
- [หลักฐานประกอบ 1](https://learn.grok.com/learn/course/directing-agents/split-one-task-across-multiple-agents/choose-how-to-split-a-task-across-agents?page=1)
- [หลักฐานประกอบ 2](https://learn.grok.com/learn/course/directing-agents/split-one-task-across-multiple-agents/run-a-task-with-multitask-and-review-the-result?page=1)

---

กลับไปที่ [สารบัญ](../catalog.md) · [หน้าแรก](../README.md)
