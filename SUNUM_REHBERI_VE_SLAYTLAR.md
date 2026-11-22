# CampusHub – User / Authentication Service
## Dönem Projesi Sunum Rehberi ve Slayt Taslağı

**Grup:** Grup 2  
**Konu:** Kullanıcı Kayıt, Giriş ve JWT Kimlik Doğrulama Servisi  
**Süre:** ~10-12 Dakika Sunum + 3 Dakika Canlı Demo  

---

## 👥 Sunum Rolleri ve Konuşmacı Dağılımı

- **Giriş, Amaç ve Ekosistem:** Elanur Erarslan (Slayt 1 - 3)
- **Mimari, Güvenlik ve Düzeltilen Açıklar:** Ülkü Gedik (Slayt 4 - 6)
- **Konteynerleştirme, Docker ve Dağıtım:** Zişan Yılmazsoy (Slayt 7 - 8)
- **Testler, Postman ve Canlı Demo:** Yurdanur Çiftçi (Slayt 9 - 11)

---

## 🖥️ Slayt Slayt Sunum İçeriği ve Konuşmacı Notları

### Slayt 1: Başlık Slaytı
- **Başlık:** CampusHub – User / Authentication Service
- **Alt Başlık:** Programlama Dilleri Dersi Dönem Projesi · Grup 2
- **Ekip:** Ülkü Gedik, Elanur Erarslan, Zişan Yılmazsoy, Yurdanur Çiftçi
- **Tarih:** Kasım 2026

> **Konuşmacı Notu (Elanur):**  
> *"Merhaba sayın hocam ve değerli arkadaşlar. Bugün sizlere CampusHub platformunun çekirdek güvenlik omurgasını oluşturan User ve Authentication mikroservisimizi sunacağız..."*

---

### Slayt 2: Projenin Amacı ve Ekosistemdeki Yeri
- **Problem:** Kampüs ekosisteminde birçok bağımsız servis var (Etkinlik, Kulüp, Kayıt vb.). Kullanıcıların merkezi, güvenli ve tek bir noktadan kimlik doğrulaması yapması gerekiyor.
- **Çözümümüz:** 
  - Merkezi Kullanıcı Kayıt ve Giriş Servisi,
  - BCrypt ile tek yönlü güvenli parola saklama,
  - Stateless JSON Web Token (JWT) üretimi,
  - API Gateway ve diğer mikroservisler için token doğrulama uç noktası (`/auth/validate`).

> **Konuşmacı Notu (Elanur):**  
> *"CampusHub çok servisli bir mimariye sahip. Bizim servisimiz kullanıcıların sisteme kaydolduğu, giriş yaptığı ve aldığı JWT token ile diğer servislere (örneğin Kulüp ve Kayıt servislerine) kendini kanıtladığı merkezi kapıdır..."*

---

### Slayt 3: Teknoloji Yığını (Tech Stack)
- **Dil:** Java 17 (LTS)
- **Framework:** Spring Boot 3.4.3 (Web, Data JPA, Security, Validation)
- **Veritabanı:** PostgreSQL 15 (Canlı & Docker), H2 Database (Bellek İçi Test)
- **Kimlik Doğrulama:** JJWT 0.12.6, BCrypt
- **Dokümantasyon:** SpringDoc OpenAPI 3 / Swagger UI
- **DevOps:** Docker, Docker Compose, Render Cloud

---

### Slayt 4: Katmanlı Mimari Tasarımı
- **Controller Katmanı:** HTTP uç noktaları, DTO validasyonu, tipli dönüşler.
- **Service Katmanı:** İş kuralları, e-posta normalizasyonu, parola eşleme, JWT üretimi/doğrulaması.
- **Repository Katmanı:** Spring Data JPA ile veritabanı soyutlama.
- **Model Katmanı:** PostgreSQL `users` tablosu varlıkları ve `Role` enum.
- **Exception Katmanı:** Merkezi `@RestControllerAdvice` ile tek tip hata formatı (`{error, message}`).

> **Konuşmacı Notu (Ülkü):**  
> *"Kodumuzu spagetti yapıdan uzak tutmak için sorumlulukların net ayrıldığı katmanlı bir mimari kurduk. Controller sadece isteği doğrular, tüm iş kuralları Service katmanındadır, veritabanına ise Repository üzerinden erişilir..."*

---

### Slayt 5: Kritik Güvenlik İyileştirmeleri (Önemli Bölüm)
- **1. Rol Yükseltme Koruması (Privilege Escalation):**
  - *Risk:* Dışarıdan kaydolan bir kullanıcının JSON içine `role: SYSTEM_ADMIN` yazarak yönetici olması.
  - *Çözümümüz:* Genel kayıt DTO'sundan rol alanı kaldırıldı; yeni kayıtlara zorunlu olarak `Role.STUDENT` atandı.
- **2. Parola Koruması:** BCrypt hashleme (Salt + Hash) ile tek yönlü şifreleme; en az 6 karakter kuralı.
- **3. E-posta Normalizasyonu:** Büyük/küçük harf duyarlılığından kaynaklanan mükerrer hesapların engellenmesi (`trim().toLowerCase()`).
- **4. Kullanıcı Numaralama Saldırısı Koruması:** Hatalı e-posta veya şifrede aynı `401 INVALID_CREDENTIALS` mesajı verilerek hangi verinin yanlış olduğunun sızdırılmaması.

> **Konuşmacı Notu (Ülkü):**  
> *"Güvenlik tarafında en kritik müdahalemiz rol yükseltme açığını kapatmak oldu. Açık kayıttan gelen herkes zorunlu öğrenci atanıyor. Ayrıca BCrypt kullanarak veritabanı sızsa bile parolaların kırılamamasını sağladık..."*

---

### Slayt 6: API Sözleşmesi & Diğer Gruplarla Entegrasyon
- `POST /auth/register` -> Yeni öğrenci oluşturma (201 Created)
- `POST /auth/login` -> Giriş yapma ve JWT token alma (200 OK)
- `GET /auth/validate` -> **Grup 1 (API Gateway)** için token geçerlilik ve claim kontrolü
- `GET /users/{id}` -> **Grup 4 (Registration Service)** için kullanıcı rol ve profil sorgulama
- `GET /health` -> Servis durum kontrolü (UP)
- `GET /swagger-ui.html` -> Canlı interaktif API dokümantasyonu

---

### Slayt 7: Konteynerleştirme ve Dağıtım (Docker & Render)
- **Optimize Dockerfile:** Multi-stage build ile hafif imaj boyutu (`eclipse-temurin:17-jre-alpine`).
- **Healthcheck:** Konteyner sağlığını canlı izleyen `HEALTHCHECK` direktifi.
- **Docker Compose:** `campushub-net` ağı altında PostgreSQL ve Auth-Service'i tek komutla ayağa kaldıran yapılandırma.
- **Bulut Dağıtımı:** Render üzerinde yönetilen PostgreSQL ve Docker web servisi.

> **Konuşmacı Notu (Zişan):**  
> *"Servisimizi bulut ve yerel ortamda sıfır konfigürasyonla çalışacak şekilde Dockerize ettik. Standart portumuz 8002'dir. Docker compose dosyamız ile Postgres ve auth servisi saniyeler içinde çalışır hale gelmektedir..."*

---

### Slayt 8: Test ve Kalite Güvencesi (%100 Başarı)
- **H2 In-Memory Veritabanı:** Testlerin dış PostgreSQL bağlantısı olmadan her ortamda bağımsız çalışabilmesi sağlandı.
- **Birim Testleri (`AuthServiceTest` - 9 Test):** Mockito ile başarılı kayıt, mükerrer e-posta (409), hatalı şifre (401), profil getirme ve token doğrulama test edildi.
- **Entegrasyon Testleri (`AuthControllerTest` - 5 Test):** MockMvc ile HTTP uçtan uca akış test edildi.
- **Toplam: 15 Testin 15'i de BAŞARILI!**

> **Konuşmacı Notu (Yurdanur):**  
> *"Yazılım kalitemizi doğrulamak için hem birim hem de MockMvc entegrasyon testleri yazdık. Testlerimiz harici bir veritabanına ihtiyaç duymadan bellek içi H2 üzerinde koşar ve 15 testin tamamı yeşildir..."*

---

### Slayt 9: Canlı Demo (Live Demo Planı)
*(Yurdanur veya Ekip Postman'i açar ve sırayla çalıştırır)*
1. **Adım 1:** `GET /health` -> Servis ayakta (`status: UP`).
2. **Adım 2:** `POST /auth/register` -> Yeni öğrenci kaydı (Ahmet Yılmaz, 201 Created).
3. **Adım 3:** `POST /auth/login` -> Giriş yapma ve JWT token elde etme.
4. **Adım 4:** `GET /auth/validate` -> Alınan Bearer token ile kullanıcının rolünün ve kimliğinin doğrulanması.

---

### Slayt 10: Programlama Dili Analizi (Java Değerlendirmesi)
- **Güçlü Yönleri:** Tip güvenliği, Spring ekosisteminin zenginliği, kurumsal standartlar.
- **Zayıf Yönleri:** DTO ve konfigürasyon kalabalığı (boilerplate), bellek tüketimi.
- **Farklı Dil Tercihi:** Yeniden başlansaydı Spring ekosistemini koruyup kod satırını yarıya indiren ve Null-Safety sunan **Kotlin** tercih edilirdi.

---

### Slayt 11: Teşekkür & Soru - Cevap
- Teşekkür ederiz.
- Sorularınız varsa yanıtlamaktan memnuniyet duyarız.

---

## 🎯 Hocanın Sorabileceği Zor Sorular ve Cevap Rehberi

### Soru 1: "JWT anahtarını kod içine gömmüşsünüz, bu güvenlik açığı değil mi?"
**Cevap:**  
*"Hocam varsayılan anahtar yerel geliştirme için kolaylık sağlasın diye konuldu; ancak sistem `jwt.secret=${JWT_SECRET:...}` şeklinde ortam değişkeninden beslenmektedir. Canlı ortamda (Render) bu anahtar panel üzerinden gizli değişken (secret) olarak verilmekte ve koddaki anahtar ezilmektedir. Ayrıca Gateway ile bu anahtar güvenli kanaldan paylaşılmaktadır."*

### Soru 2: "Normal kullanıcıların admin olmasını nasıl engellediniz?"
**Cevap:**  
*"Kayıt DTO'sundan role alanını tamamen çıkarttık. `AuthService.register()` metodumuzda kullanıcı rolü doğrudan ve zorunlu olarak `Role.STUDENT` atanmaktadır. Yönetici rolleri veritabanı tohumlama (seed) veya korumalı iç servislerle verilebilir."*

### Soru 3: "Testleri çalıştırırken PostgreSQL kapalıysa testleriniz patlar mı?"
**Cevap:**  
*"Hayır hocam patlamaz. Çünkü test profilimizde (`src/test/resources/application.properties`) bellek içi çalışan **H2 veritabanı** yapılandırdık. `mvn test` dediğimizde dışarıda Postgres kurulu olmasa bile 15 testin tamamı saniyeler içinde başarıyla geçer."*

### Soru 4: "Diğer servisler bir kullanıcının kim olduğunu nasıl anlıyor?"
**Cevap:**  
*"Servisimiz iki yöntem sunuyor: Birincisi, ürettiğimiz JWT token içerisinde `userId`, `role` ve `name` gibi claim'ler şifreli ve imzalı olarak zaten yer alıyor. İkincisi, token'ın süresinin dolup dolmadığını ve imzasını doğrulamak isteyen Gateway için özel olarak `GET /auth/validate` endpoint'ini geliştirdik."*
