🚗 Honda Car Selling Interactive Dashboard

จัดทำโดย: [นางสาวชนาภัทร โมฮารัม 167404910006]
ลิงก์สำหรับเข้าใช้งาน Dashboard: **https://spotify-tracks-dataset-dashboard-htzxvwtcevboebzuxxqbja.streamlit.app/**
ชุดข้อมูลที่ใช้ (Dataset): Honda Car Selling จาก Kaggle (ไฟล์ .CSV)
**link https://www.kaggle.com/datasets/themrityunjaypathak/honda-car-selling dowloadcsv**

🛠️ 1. วัตถุประสงค์และเครื่องมือที่ใช้ในการพัฒนา

โปรเจกต์นี้เป็นการสร้าง Interactive Dashboard สำหรับวิเคราะห์ข้อมูลการขายรถยนต์ Honda โดยสามารถใช้งานผ่าน Web Browser ได้ทันที

Dashboard นี้ช่วยให้ผู้ใช้งานสามารถวิเคราะห์:

แนวโน้มราคาขายรถในแต่ละปี

ความสัมพันธ์ระหว่างระยะทางกับราคา

เปรียบเทียบราคาตามประเภทเกียร์และเชื้อเพลิง

ตรวจสอบข้อมูลรายละเอียดรถแต่ละคัน

🧰 เครื่องมือที่ใช้

ภาษาที่ใช้: Python

Streamlit: สำหรับสร้าง Web Application และ Interactive UI

Pandas: สำหรับจัดการและวิเคราะห์ข้อมูลตาราง (Dataframe)

Plotly: สำหรับสร้างกราฟ Interactive และแสดงตัวเลขบนกราฟ (Data Labels)

📖 2. คู่มือการใช้งาน Dashboard (User Guide)
✅ ขั้นตอนที่ 1: การอัปโหลดข้อมูล

เมื่อเปิดลิงก์ Dashboard ขึ้นมา ให้มองที่แถบเมนูด้านซ้ายมือ (Sidebar)

กดปุ่ม "Browse files" แล้วเลือกไฟล์ Honda Car Selling นามสกุล .CSV ที่ดาวน์โหลดจาก Kaggle

เมื่ออัปโหลดสำเร็จ ระบบจะแสดงข้อมูลและกราฟอัตโนมัติ


<img width="1428" height="384" alt="image" src="https://github.com/user-attachments/assets/48a95994-6f6b-45a0-a1a1-f72433c1f50d" />


✅ ขั้นตอนที่ 2: การกรองข้อมูลแบบเฉพาะเจาะจง

หลังจากอัปโหลดไฟล์สำเร็จ แถบด้านซ้ายมือจะแสดงเมนู "Filter ข้อมูล"

ผู้ใช้สามารถกรองข้อมูลได้หลายรูปแบบ เช่น:

เลือกปีที่ต้องการดู

เลือกประเภทเกียร์ (Transmission)

เลือกประเภทเชื้อเพลิง (Fuel Type)

เมื่อมีการเลือก Filter ระบบจะอัปเดตกราฟและสถิติแบบ Real-time

<img width="369" height="457" alt="image" src="https://github.com/user-attachments/assets/352b9695-cf8a-45fd-988b-4480c0c45aac" />


✅ ขั้นตอนที่ 3: การดูสถิติและกราฟแสดงผล

พื้นที่หลักของหน้าจอจะแสดงสถิติสำคัญและกราฟ เช่น:

📊 กราฟที่แสดงใน Dashboard

Price Distribution (Histogram)
แสดงการกระจายตัวของราคาขายรถทั้งหมด

Price vs Kms Driven (Scatter Plot)
แสดงความสัมพันธ์ระหว่างระยะทางที่รถวิ่งกับราคาขาย

Average Price by Year (Line Chart)
แสดงแนวโน้มราคาเฉลี่ยของรถ Honda ในแต่ละปี

กราฟทั้งหมดเป็นแบบ Interactive:

สามารถซูมเข้า/ออกได้

Hover ดูรายละเอียดข้อมูลแต่ละจุด

แสดงตัวเลขกำกับบนกราฟ (Data Labels)

<img width="1454" height="674" alt="image" src="https://github.com/user-attachments/assets/635ffef2-e5e4-4476-b88e-8f038e537ce1" />


✅ ขั้นตอนที่ 4: การดูรายละเอียดข้อมูลทั้งหมด

เมื่อเลื่อนลงมาด้านล่างสุดของ Dashboard จะพบกับตารางแสดงรายละเอียดข้อมูลดิบ (Raw Data) ทั้งหมดที่ผ่านการกรองแล้ว

ผู้ใช้สามารถ:

เลื่อนดูข้อมูลแต่ละคอลัมน์

ตรวจสอบรายละเอียดรถ เช่น รุ่น ปี ราคา ระยะทาง

ดาวน์โหลดข้อมูลที่กรองแล้วเป็นไฟล์ CSV

<img width="1393" height="611" alt="image" src="https://github.com/user-attachments/assets/eebb1062-69c7-4d69-89e3-8bbaab568dd3" />
