# API Testing Lab

Bu proje, REST API'lerin Postman ve Newman kullanılarak
fonksiyonel testlerinin gerçekleştirilmesi amacıyla hazırlanmıştır.

## Kullanılan Teknolojiler

- Postman
- Newman 6.2.3
- Python
- FastAPI
- JSONPlaceholder

## Gerçekleştirilen Testler

- GET, POST, PATCH ve DELETE istekleri
- HTTP durum kodu doğrulama
- Yanıt içeriği ve veri tipi kontrolü
- Collection ve environment değişkenleri
- CRUD test zinciri
- Negatif testler
- Sınır değer analizi (17, 18, 70, 71)

## Test Sonuçları

| API | İstek | Başarılı | Başarısız | Ortalama Yanıt |
|---|---:|---:|---:|---:|
| JSONPlaceholder | 3 | 16 | 0 | 312 ms |
| Student API | 11 | 16 | 0 | 9 ms |
| Toplam | 14 | 32 | 0 | - |

Toplam 32 doğrulamanın tamamı başarıyla sonuçlanmıştır.

## Hata Analizi

Testler sırasında boş değişken değerleri, tekrarlanan email
adresleri ve sunucu bağlantı hataları ile karşılaşılmıştır.
Değişkenler düzeltilmiş, benzersiz email üretimi kullanılmış
ve yerel API yeniden başlatılarak testler tamamlanmıştır.

## Projeyi Çalıştırma

Öğrenci API'sini başlatmak için:

```bash
cd student-api
python -m pip install -r requirements.txt
python -m uvicorn main:app --port 8001
```

Swagger: http://127.0.0.1:8001/docs

## Newman Kurulumu

```bash
npm install -g newman
```

## Testleri Çalıştırma

Projenin ana dizininde:

```bash
newman run "collections/JSONPlaceholder API Tests.postman_collection.json" -e "environments/JSONPlaceholder Environment.postman_environment.json"
```

```bash
newman run "collections/Student API Tests.postman_collection.json"
```

## Proje Kapsamı

JSONPlaceholder yazma işlemleri kalıcı değildir.
Student API verileri bellekte tutulmaktadır.
Kimlik doğrulama ve veritabanı kullanılmamıştır.
Testlerde sentetik öğrenci bilgileri kullanılmıştır.

Newman test raporları reports klasöründe bulunmaktadır.