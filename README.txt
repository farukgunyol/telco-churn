PostgreSQL ile müşteri kaybı tahmini

Bu projede telekom müşterilerinin aboneliği bırakıp bırakmayacağını
tahmin etmeye çalıştım. CSV'yi PostgreSQL'e yükledim. Python veriyi
SQL ile okuyup Random Forest modelini eğitiyor ve test tahminlerini
tekrar PostgreSQL'e yazıyor.

Nasıl çalıştırılır?

Docker Desktop'ı aç. Aşağıdaki veri setinin CSV dosyasını indirip
proje klasöründe data/churn.csv adıyla kaydet.
https://www.kaggle.com/datasets/blastchar/telco-customer-churn

Proje klasöründe PowerShell'i aç ve şu komutları sırayla çalıştır:

docker compose up -d --build
docker compose ps -a
docker compose logs train

train satırında Exited (0) yazdığında eğitim bitmiştir. Logda
7.043 müşteri ve PostgreSQL'e yazılan 1.409 test tahmini görünür.

Sonuçlara nereden bakılır?

pgAdmin'de 127.0.0.1 adresine 5433 portundan bağlan. Veritabanı
churn_db, kullanıcı admin, yerel demo parolası churn_demo_local.
Query Tool'da demo.sql dosyasını aç. İlk sorgu müşteri ve tahmin
sayılarını verir. İkinci sorgu, müşteri bilgisiyle tahmini
customer_id üzerinden birleştirir.

Projeyi kapatmak için docker compose down çalıştır.
