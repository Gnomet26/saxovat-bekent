
=================================================================================
============= Foydalanuvchi registratsiyasi uchun API namunasi ==================
=================================================================================


curl -X POST http://127.0.0.1:8000/api/auth/register/ \
     -H "Content-Type: application/json" \
     -d '{
           "ism": "Asadbek",
           "familya": "Masharipov",
           "tel_raqam": "+998123456789",
           "passport_id": "AB1234567",
           "password": "StrongPassword123!"
         }'

=================================================================================

=================================================================================
================= Foydalanuvchi Logini uchun API namunasi =======================
=================================================================================

curl -X POST http://127.0.0.1:8000/api/auth/login/ \
     -H "Content-Type: application/json" \
     -d '{
           "passport_id": "AB1234567",
           "password": "StrongPassword123!"
         }'

=================================================================================

=================================================================================
=================== Foydalanuvchi Logouti uchun API namunasi ====================
=================================================================================

curl -X POST http://127.0.0.1:8000/api/auth/logout/ \
     -H "Content-Type: application/json" \
     -H "Authorization: Token 54fb6eb34f713e3321c5f383fd7d2874969938aa"

=================================================================================

=================================================================================
============== Foydalanuvchi E`lon yaratishi uchun API namunasi =================
=================================================================================

curl -X POST "http://127.0.0.1:8000/api/content/create/" \
     -H "Authorization: Token cc30e702e01e81cf869a8143ee366c66bda5c990" \
     -H "Content-Type: multipart/form-data" \
     -F "rasm_1=@/home/gnomet17/Pictures/Screenshots/image_1.png" \
     -F "rasm_2=@/home/gnomet17/Pictures/Screenshots/image_1.png" \
     -F "rasm_3=@/home/gnomet17/Pictures/Screenshots/image_1.png" \
     -F "rasm_4=@/home/gnomet17/Pictures/Screenshots/image_1.png" \
     -F "passport_old_rasm=@/home/gnomet17/Pictures/Screenshots/image_1.png" \
     -F "passport_orqa_rasm=@/home/gnomet17/Pictures/Screenshots/image_1.png" \
     -F "guvohnoma_rasm=@/home/gnomet17/Pictures/Screenshots/image_1.png" \
     -F "karta_raqam=8600123456789012" \
     -F "elon_matni=E’lon 19: Chegirmalar faqat bugun!" \
     -F "shaxar=Mang`it" \
     -F "tuman=Amudaryo" 
==================================================================================

==================================================================================
========== Foydalanuvchi faqat o`zining elonini ko'rishi APi namuna ==============
==================================================================================

curl -X GET http://localhost:8000/api/content/get_me/ \
     -H "Authorization: Token d85e2b21daa9fd7524c5f204e39bda2b709df564"

==================================================================================

==================================================================================
================= Barhca e`lonlarni ko'rish uchun API namuna =====================
==================================================================================

curl -X GET http://localhost:8000/api/content/all/

==================================================================================

==================================================================================
=============== To'lov qismidagi ma'lumotlarni olish API namunasi ================
==================================================================================

curl -X GET http://127.0.0.1:8000/api/utils/get_data/

==================================================================================

==================================================================================
==================== Statistika ma'lumotlarini olish API namuna ==================
==================================================================================

curl -X GET http://127.0.0.1:8000/api/auth/statistika/

==================================================================================

==================================================================================
========================== Xabar yozishga API namuna =============================
==================================================================================

curl -X POST "http://127.0.0.1:8000/api/message/create/" \
     -H "Authorization: Token ac8cfdd3e3cf164fe4a98c6b19a8175e09ea4578" \
     -H "Content-Type: application/json" \
     -d '{"xabar_matn": "Bu test xabari!"}'

==================================================================================

==================================================================================
========================= Xabarni o'qish uchun API namunasi ======================
==================================================================================

curl -X GET "http://127.0.0.1:8000/api/message/get_all_m/" \
     -H "Authorization: Token ac8cfdd3e3cf164fe4a98c6b19a8175e09ea4578"

==================================================================================
