# โครงการตำราการจัดทำงบการเงินรวมระดับบัณฑิตศึกษา (TFRS / IFRS)

คลังต้นแบบแอปพลิเคชันประกอบการเรียนรู้ (Open-Science Companion Web Apps) และสคริปต์ตรวจประเมินคุณภาพอิสระ 4 ด่าน สำหรับเผยแพร่ผ่าน **GitHub Pages** บนบัญชี **Drvitpd**

## โครงสร้างคลังข้อมูล (Repository Structure)
- `index.html` — หน้าสารบัญรวม 12 บทของตำรา
- `ch01/index.html` — แอปประกอบการเรียนรู้บทที่ 1 (5 โมดูล: ห้องทดลอง 3 ทฤษฎี, เมทริกซ์, TFRS 18, ฐานข้อมูล Big 4, แบบทดสอบ)
- แอปแต่ละบทเข้ารหัสด้วยรหัสเข้าแอปรายบทที่พิมพ์ไว้หน้าเปิดบทในตำรา
- `qa/independent_audit_ch.py` — สคริปต์ตรวจคุณภาพอิสระ 4 ด่าน (ตรวจหลักฐาน, ตัวอย่างคำนวณ, คำต้องห้าม และความสมบูรณ์ระดับ A+)

## วิธีเผยแพร่ขึ้น GitHub Pages (บัญชี Drvitpd)
1. สร้าง Repository ใหม่ชื่อ `tfrs-consolidation-textbook` (เลือก Public) ที่ `https://github.com/Drvitpd`
2. อัปโหลดไฟล์ทั้งหมดในชุดนี้ขึ้นสาขา `main`
3. ไปที่ **Settings → Pages → Build and deployment → Source: Deploy from a branch (`main` / `/ (root)`)** แล้วกด **Save**
4. เว็บแอปพลิเคชันจะพร้อมใช้งานทันทีที่ `https://drvitpd.github.io/tfrs-consolidation-textbook/` (และนำ URL ของแต่ละบทไปสร้าง QR Code ใส่ไว้ในองค์ประกอบที่ 9 ของหนังสือ)
