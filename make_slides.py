import os

BASE_DIR = r"C:\Users\msi\Desktop\campushub-auth-service"

# Bu script SUNUM_SLAYTLARI.md dosyasını oluşturur
sunum_slaytlari_content = """# CampusHub – User / Authentication Service
## 12 Slaytlık Resmi Dönem Projesi Sunum İçeriği ve Konuşmacı Metinleri

**Ders:** Programlama Dilleri Dersi Dönem Projesi  
**Grup:** Grup 2  
**Modül:** User / Authentication Service  
**Süre:** 12 - 15 Dakika (Sunum + Canlı Demo)  
**Ekip ve Rol Dağılımı (3'er Slayt):**
- **Kişi 1 (Elanur Erarslan - Genel Yönetici ve Cloud Sorumlusu):** Slayt 1, 2, 3 *(Giriş, Problem Tanımı, Teknoloji Yığını)*
- **Kişi 2 (Ülkü Gedik - API Entegrasyonu ve İş Mantığı Sorumlusu):** Slayt 4, 5, 6 *(Katmanlı Mimari, Güvenlik İyileştirmeleri, JWT ve API Sözleşmesi)*
- **Kişi 3 (Zişan Yılmazsoy - GitHub ve Docker Sorumlusu):** Slayt 7, 8, 9 *(Konteynerleştirme, Docker Compose, Ortam Değişkenleri ve Render)*
- **Kişi 4 (Yurdanur Çiftçi - Postman ve Test Sorumlusu):** Slayt 10, 11, 12 *(Test Altyapısı, Canlı Demo Akışı, Java Değerlendirmesi ve Kapanış)*

---

### Slayt 1
- **[Slayt Başlığı]:** CampusHub – User & Authentication Service
- **[Sorumlu Kişi]:** Kişi 1 – Elanur Erarslan (Genel Yönetici ve Cloud Sorumlusu)
- **[Slaytta Görünecek Kısa Maddeler]:**
  - **Proje:** CampusHub Dijital Kampüs Ekosistemi
  - **Servis:** User & Authentication Service (Grup 2)
  - **Temel Misyon:** Merkezi kimlik doğrulama, güvenli kayıt, JWT tabanlı oturum yönetimi ve yetkilendirme
  - **Ekip Üyeleri:** Elanur Erarslan, Ülkü Gedik, Zişan Yılmazsoy, Yurdanur Çiftçi
- **[Önerilen Görsel/Diyagram]:** CampusHub mikroservis ekosisteminin merkezinde konumlanmış kilit ikonlu "Auth Service" mimari şeması ve ekip üyelerinin görev tablosu.
- **[Konuşmacı Notu]:**
  "Merhaba sayın hocam ve değerli arkadaşlar. Bugün sizlere Programlama Dilleri dönem projemiz kapsamında geliştirdiğimiz CampusHub platformunun güvenlik ve kimlik omurgasını oluşturan User ve Authentication mikroservisimizi sunacağız. Ekibimiz dört kişiden oluşuyor: Ben Elanur Erarslan proje yönetimi ve bulut altyapısından sorumluyum; Ülkü arkadaşımız API ve iş mantığını, Zişan arkadaşımız Docker ve GitHub süreçlerini, Yurdanur arkadaşımız ise test ve kalite güvencesini üstlendi. Sunumumuz boyunca servisimizin mimarisini, kapattığımız kritik güvenlik açıklarını, konteyner yapısını ve yazdığımız testleri sizlerle paylaşacağız."

---

### Slayt 2
- **[Slayt Başlığı]:** Problem Tanımı ve Neden Bağımsız Auth Servisi?
- **[Sorumlu Kişi]:** Kişi 1 – Elanur Erarslan (Genel Yönetici ve Cloud Sorumlusu)
- **[Slaytta Görünecek Kısa Maddeler]:**
  - **Dağınık Yapı Problemi:** Birden fazla mikroservisin (Kulüp, Kayıt vb.) kendi içinde kullanıcı yönetmeye çalışması güvenlik ve veri tutarsızlığı yaratır.
  - **Merkezi Çözüm (Single Source of Truth):** Kullanıcı verilerinin tek bir güvenli veritabanında toplanması.
  - **Gevşek Bağlılık (Loosely Coupled):** Servislerin kullanıcı doğrulama yükünden kurtulup kendi iş mantıklarına odaklanması.
  - **Stateless (Durumsuz) Oturum:** Sunucu belleğinde oturum tutmadan, token tabanlı ölçeklenebilir yapı.
- **[Önerilen Görsel/Diyagram]:** Sol tarafta her servisin ayrı veritabanına bağlandığı karmaşık/güvensiz yapı; sağ tarafta ise merkezi Auth Service üzerinden haberleşen düzenli mikroservis mimarisi karşılaştırması.
- **[Konuşmacı Notu]:**
  "CampusHub çok paydaşlı ve çok servisli bir sistem. Eğer her servis (örneğin kulüp veya etkinlik servisi) kendi içinde kullanıcı şifresi tutmaya veya oturum yönetmeye çalışsaydı, hem büyük güvenlik açıkları oluşur hem de kampüs genelinde veri tutarsızlığı yaşanırdı. Biz bu problemi merkezi bir kimlik doğrulama servisi kurarak çözdük. Servisimiz 'Single Source of Truth' yani tek doğruluk kaynağı olarak çalışıyor; kullanıcı kaydını alıyor, şifreleri güvenle saklıyor ve diğer servislere durumsuz (stateless) bir token dağıtarak tüm ekosistemin güvenliğini garanti altına alıyor."

---

### Slayt 3
- **[Slayt Başlığı]:** Teknoloji Yığını ve Seçim Kriterleri
- **[Sorumlu Kişi]:** Kişi 1 – Elanur Erarslan (Genel Yönetici ve Cloud Sorumlusu)
- **[Slaytta Görünecek Kısa Maddeler]:**
  - **Çekirdek:** Java 17 LTS & Spring Boot 3.4.3
  - **Veri Katmanı:** PostgreSQL 15 & Spring Data JPA (Hibernate 6)
  - **Güvenlik & Token:** Spring Security 6 & JJWT 0.12.6
  - **Doğrulama:** Jakarta Bean Validation (Hibernate Validator)
  - **Dokümantasyon:** SpringDoc OpenAPI 3 / Swagger UI (v2.8.5)
  - **DevOps:** Docker, Docker Compose, Render Bulut Platformu
- **[Önerilen Görsel/Diyagram]:** Java, Spring Boot, PostgreSQL, Docker, JWT ve Swagger logolarını içeren katmanlı teknoloji piramidi.
- **[Konuşmacı Notu]:**
  "Teknoloji seçimlerimizi yaparken kurumsal standartları, tip güvenliğini ve topluluk desteğini göz önünde bulundurduk. Çekirdekte modern Java 17 LTS sürümünü ve Spring Boot 3.4.3'ü kullandık. Veritabanı olarak güçlü ACID garantisi sunan PostgreSQL 15'i tercih ettik. Güvenlik tarafında endüstri standardı Spring Security ve JJWT kütüphanesinden yararlandık. Ayrıca API'lerimizi şeffaf bir şekilde dokümante etmek için Swagger UI ve OpenAPI standartlarını projeye entegre ettik. Şimdi mimari detayları ve iş mantığını anlatması için sözü Ülkü arkadaşıma bırakıyorum."

---

### Slayt 4
- **[Slayt Başlığı]:** Katmanlı Mimari ve Veritabanı Tasarımı
- **[Sorumlu Kişi]:** Kişi 2 – Ülkü Gedik (API Entegrasyonu ve İş Mantığı Sorumlusu)
- **[Slaytta Görünecek Kısa Maddeler]:**
  - **Sorumlulukların Ayrılığı (Separation of Concerns):**
    - `Controller`: İstek karşılama, DTO doğrulama ve tipli `ResponseEntity<T>` yanıtları.
    - `Service`: Çekirdek iş kuralları, e-posta normalizasyonu, şifreleme ve token üretimi.
    - `Repository`: Spring Data JPA soyutlaması (`findByEmail`, `existsByEmail`).
  - **Veritabanı Modeli (`User`):** `id`, `name`, `email` (Unique), `password` (BCrypt Hash), `role`.
  - **Rol Sistemi (`Role`):** `STUDENT`, `CLUB_ADMIN`, `SYSTEM_ADMIN`.
- **[Önerilen Görsel/Diyagram]:** Controller -> Service -> Repository -> PostgreSQL veri akışını ve `User` entity şemasını gösteren katmanlı blok diyagramı.
- **[Konuşmacı Notu]:**
  "Teşekkürler Elanur. Servisimizin kod tabanını tasarlarken kurumsal yazılım prensiplerine sadık kaldık ve katmanlı bir mimari benimsedik. Main sınıfımız sadece başlatıcıdır; hiçbir iş kodu içermez. Controller katmanımız dış dünyadan gelen JSON isteklerini karşılar ve `@Valid` anotasyonuyla denetler. Tüm iş kuralları, şifre eşleştirmeleri ve token üretimi Service katmanımızda toplanmıştır. Veritabanında `users` tablomuz bulunmaktadır; kullanıcılarımızın ad, benzersiz e-posta, hashlenmiş parola ve rol bilgileri burada tutulur. Rol yapımızda ise Öğrenci, Kulüp Yöneticisi ve Sistem Yöneticisi olmak üzere üç seviye tanımladık."

---

### Slayt 5
- **[Slayt Başlığı]:** Güvenlik Mimarisi ve Kritik Açıkların Kapatılması
- **[Sorumlu Kişi]:** Kişi 2 – Ülkü Gedik (API Entegrasyonu ve İş Mantığı Sorumlusu)
- **[Slaytta Görünecek Kısa Maddeler]:**
  - **1. Rol Yükseltme Açığının Engellenmesi:** Dış kayıt isteğinden rol alanı kaldırıldı; herkese açık kayıtta rol zorunlu `Role.STUDENT` yapıldı.
  - **2. Parola Güvenliği:** Açık metin şifre saklama kesinlikle yasaktır; `BCryptPasswordEncoder` (Salt + Hash) kullanıldı. Minimum parola sınırı 6 karaktere çıkarıldı.
  - **3. E-posta Normalizasyonu:** Büyük/küçük harf çakışmalarını önlemek için e-postalar `trim().toLowerCase()` ile filtrelendi.
  - **4. Kullanıcı Numaralama Saldırısı Koruması:** Hatalı şifrede de, kayıtlı olmayan e-postada da aynı `401 INVALID_CREDENTIALS` yanıtı dönülerek bilgi sızıntısı engellendi.
- **[Önerilen Görsel/Diyagram]:** Sol tarafta kötü niyetli bir isteğin (`role: SYSTEM_ADMIN`) sistem tarafından reddedilip zorunlu `STUDENT` rolüne dönüştürüldüğünü gösteren güvenlik kalkanı diyagramı.
- **[Konuşmacı Notu]:**
  "Kimlik doğrulama servisleri saldırganların ilk hedefidir. İlk incelemelerimizde tespit ettiğimiz en kritik güvenlik açığı rol yükseltmeydi; kullanıcılar istek gövdesine `role: SYSTEM_ADMIN` yazarak kendilerini yönetici yapabiliyordu. Bu açığı kökünden kapattık: Kayıt DTO'sundan bu alanı çıkardık ve `AuthService` içinde yeni kaydolan her kullanıcıya zorunlu olarak `STUDENT` rolü atadık. Parolalar hiçbir zaman veritabanında düz metin olarak tutulmaz; tek yönlü BCrypt algoritmasıyla hashlenir. Ayrıca kullanıcı numaralama saldırılarını engellemek adına, e-posta mı yoksa şifre mi yanlış olduğunu dışarı sızdırmıyor; her iki durumda da aynı 401 hata kodunu dönüyoruz."

---

### Slayt 6
- **[Slayt Başlığı]:** JWT Yaşam Döngüsü ve Mikroservis Entegrasyonu
- **[Sorumlu Kişi]:** Kişi 2 – Ülkü Gedik (API Entegrasyonu ve İş Mantığı Sorumlusu)
- **[Slaytta Görünecek Kısa Maddeler]:**
  - **Token Yapısı:** HMAC-SHA256 algoritması, 24 saat geçerlilik (`JWT_EXPIRATION`).
  - **Taşınan Claim'ler:** `sub` (e-posta), `userId`, `role`, `name`.
  - **Token Doğrulama:** Yeni eklenen `GET /auth/validate` uç noktası (`Authorization: Bearer <token>`).
  - **Grup 1 (API Gateway) Entegrasyonu:** Gateway, gelen isteklerdeki token'ı bizim servisimiz üzerinden anlık doğrular.
  - **Grup 4 (Registration Service) Entegrasyonu:** `GET /users/{id}` ucu ile kullanıcı profil ve rol kontrolü sağlanır.
- **[Önerilen Görsel/Diyagram]:** İstemci -> API Gateway -> Auth Service (Token Doğrulama) -> Hedef Mikroservis sequence (zaman) diyagramı.
- **[Konuşmacı Notu]:**
  "Kullanıcı başarıyla giriş yaptığında kendisine dijital olarak imzalanmış bir JWT token teslim edilir. Bu token içerisinde kullanıcının ID'si, e-postası ve rolü güvenli bir şekilde taşınır. Önceki yapıda token üretiliyor ama doğrulanamıyordu. Gateway ve diğer servislerin token'ı kontrol edebilmesi için `GET /auth/validate` uç noktasını geliştirdik. Örneğin Grup 1'in yönettiği API Gateway, gelen isteklerin geçerliliğini bu uç nokta üzerinden sorgular; Grup 4 Registration servisi ise `GET /users/{id}` üzerinden kullanıcının yetkisini teyit eder. Şimdi altyapı ve Docker mimarisini anlatmak üzere sözü Zişan arkadaşıma devrediyorum."

---

### Slayt 7
- **[Slayt Başlığı]:** Konteynerleştirme ve Multi-Stage Dockerfile Tasarımı
- **[Sorumlu Kişi]:** Kişi 3 – Zişan Yılmazsoy (GitHub ve Docker Sorumlusu)
- **[Slaytta Görünecek Kısa Maddeler]:**
  - **Multi-Stage Build Mimarisi:**
    - *Aşama 1 (Build):* `eclipse-temurin:17-jdk-alpine` ile Maven derlemesi ve paketleme.
    - *Aşama 2 (Runtime):* `eclipse-temurin:17-jre-alpine` ile hafif, yalın ve güvenli çalışma ortamı.
  - **İmaj Optimizasyonu:** Kaynak kodlar ve derleme araçları nihai konteynere alınmaz; yalnızca JAR çalıştırılır.
  - **Entegre Sağlık Takibi:** Docker `HEALTHCHECK` direktifi ile `/health` ucunun 30 saniyede bir otomatik izlenmesi.
  - **Port Standardizasyonu:** Çakışmalar giderildi, standart port `8002` olarak tanımlandı.
- **[Önerilen Görsel/Diyagram]:** JDK içeren ağır build aşamasından yalnızca JAR dosyasının hafif JRE Alpine imajına aktarıldığını gösteren Multi-Stage Docker şeması.
- **[Konuşmacı Notu]:**
  "Teşekkürler Ülkü. Ben servisimizin konteynerleştirme, ortam yapılandırması ve bulut dağıtım süreçlerini aktaracağım. Servisimizi Dockerize ederken kurumsal best-practice olan 'Multi-Stage Build' tekniğini kullandık. İlk aşamada JDK 17 imajı ile projemizi derleyip paketliyoruz; ikinci aşamada ise sadece hafif bir JRE 17 Alpine imajına JAR dosyamızı kopyalıyoruz. Bu sayede hem konteyner boyutunu ciddi oranda düşürdük hem de kaynak kodları dışarıda tutarak imaj güvenliğini artırdık. Ayrıca konteyner içerisine eklediğimiz `HEALTHCHECK` direktifi sayesinde servisimizin canlılığı Docker tarafından 30 saniyede bir otomatik denetlenmektedir."

---

### Slayt 8
- **[Slayt Başlığı]:** Docker Compose ile Mikroservis Orkestrasyonu
- **[Sorumlu Kişi]:** Kişi 3 – Zişan Yılmazsoy (GitHub ve Docker Sorumlusu)
- **[Slaytta Görünecek Kısa Maddeler]:**
  - **Çift Konteyner Mimarisi:**
    - `auth-service`: Uygulama konteyneri (Port: 8002)
    - `auth-db`: PostgreSQL 15 Alpine veritabanı (Port: 5433 -> 5432)
  - **İzole Ağ (`campushub-net`):** İki konteynerin güvenli köprü ağında haberleşmesi.
  - **Veri Kalıcılığı:** Konteyner kapansa bile verilerin kaybolmaması için `auth_db_data` volume yapısı.
  - **Tek Komutla Kurulum:** `docker compose up --build -d` ile bağımlılıksız sıfır kurulum.
- **[Önerilen Görsel/Diyagram]:** Docker host içerisinde `campushub-net` ağı ile birbirine bağlı `auth-service` ve `auth-db` konteynerlerini gösteren orkestrasyon diyagramı.
- **[Konuşmacı Notu]:**
  "Geliştiricilerin veya test ekibinin yerel bilgisayarında PostgreSQL kurulu olmak zorunda olmamalıdır. Bu bağımlılığı ortadan kaldırmak için `docker-compose.yml` orkestrasyonunu kurduk. Sistemimizde iki konteyner birlikte çalışır: Biri PostgreSQL 15 veritabanımız, diğeri ise Spring Boot uygulamamızdır. Bu iki konteyner `campushub-net` adlı izole bir Docker ağı üzerinden güvenle haberleşir. Veritabanı verileri Docker volume'ünde saklandığı için konteyner silinse bile kullanıcı verileri kaybolmaz. Ekip üyelerimiz veya jüri tek bir `docker compose up` komutuyla tüm sistemi saniyeler içinde ayağa kaldırabilir."

---

### Slayt 9
- **[Slayt Başlığı]:** Ortam Değişkenleri Yönetimi ve Render Dağıtımı
- **[Sorumlu Kişi]:** Kişi 3 – Zişan Yılmazsoy (GitHub ve Docker Sorumlusu)
- **[Slaytta Görünecek Kısa Maddeler]:**
  - **Konfigürasyon Eşitlemesi:** `.env.example`, `application.properties`, Compose ve Render'daki değişken adları ve portlar (`8002`) eşitlendi.
  - **`application.properties` Düzeltmesi:** Yanlış klasördeki dosya standart `src/main/resources` altına taşındı ve JAR paketine dahil edildi.
  - **Bulut Dağıtımı (Render):** `render.yaml` ile yönetilen PostgreSQL ve Docker web servisi dağıtımı.
  - **Secret Yönetimi:** `JWT_SECRET` anahtarının kod yerine bulut panelinde gizli ortam değişkeni olarak tutulması.
  - **CORS Yapılandırması:** Frontend tarayıcı isteklerine izin veren güvenli CORS politikası.
- **[Önerilen Görsel/Diyagram]:** Ortam değişkenlerinin (.env ve Render paneli) Spring Boot uygulamasına nasıl enjekte edildiğini ve Render bulut mimarisini gösteren görsel.
- **[Konuşmacı Notu]:**
  "Projenin ilk halinde en büyük sorunlardan biri, `application.properties` dosyasının yanlış klasörde olması ve portların uyumsuzluğuydu. Dosyayı standart kaynak klasörüne taşıyarak JAR içerisine girmesini sağladık; portları ve veritabanı değişkenlerini tüm dosyalarda 8002 standardına kavuşturduk. Bulut tarafında ise projemizi Render platformu üzerinde `render.yaml` dosyasıyla otomatik dağıtıma hazır hale getirdik. Güvenlik gereği JWT anahtarımızı ve hassas şifreleri kodda sabit bırakmadık; bulut ortamında ortam değişkeni (environment variable) olarak yönetiyoruz. Şimdi testlerimizi ve canlı demoyu sunması için sözü Yurdanur arkadaşıma bırakıyorum."

---

### Slayt 10
- **[Slayt Başlığı]:** Test Stratejisi ve Kalite Güvencesi (%100 Başarı)
- **[Sorumlu Kişi]:** Kişi 4 – Yurdanur Çiftçi (Postman ve Test Sorumlusu)
- **[Slaytta Görünecek Kısa Maddeler]:**
  - **Dış Bağımsız Test Ortamı:** Bellek içi (in-memory) **H2 Veritabanı** yapılandırması.
  - **Birim Testleri (`AuthServiceTest`):** 9 test (Mockito ile izole servis mantığı, rol kontrolü, şifre eşleme).
  - **Entegrasyon Testleri (`AuthControllerTest`):** 5 test (MockMvc ile uçtan uca HTTP istekleri ve validasyon).
  - **Bağlam Testi (`AuthServiceApplicationTests`):** 1 test (Spring ApplicationContext doğrulaması).
  - **Test Sonucu:** 15 Testin 15'i de BAŞARILI (`BUILD SUCCESS`, 0 Hata, 0 Başarısızlık).
- **[Önerilen Görsel/Diyagram]:** Test piramidini gösteren şema (Birim Testler -> Entegrasyon Testleri) ve terminaldeki yeşil `BUILD SUCCESS / Tests run: 15, Failures: 0, Errors: 0` çıktısının ekran görüntüsü.
- **[Konuşmacı Notu]:**
  "Teşekkürler Zişan. Ben servisimizin test altyapısını, kalite güvence süreçlerini ve canlı demoyu aktaracağım. Bir servisin kodunun yazılmış olması yetmez; her koşulda doğru çalıştığının kanıtlanması gerekir. Projemizde dışarıda PostgreSQL çalışmasa bile testlerin hatasız koşabilmesi için test profiline bellek içi H2 veritabanını entegre ettik. Mockito kullanarak yazdığımız 9 birim testinde; başarılı kayıt, mükerrer e-posta engelleme, hatalı şifre kontrolü ve token doğrulama mantığını %100 doğruladık. MockMvc ile yazdığımız 5 entegrasyon testinde ise HTTP katmanını denetledik. `mvn test` komutunu çalıştırdığımızda 15 testin tamamı sıfır hata ile başarıyla sonuçlanmaktadır."

---

### Slayt 11
- **[Slayt Başlığı]:** Canlı Demo ve Postman Doğrulama Akışı
- **[Sorumlu Kişi]:** Kişi 4 – Yurdanur Çiftçi (Postman ve Test Sorumlusu)
- **[Slaytta Görünecek Kısa Maddeler]:**
  - **Postman Koleksiyonu:** `postman/campushub-auth-service.postman_collection.json`
  - **Uçtan Uca Canlı Test Senaryosu:**
    - *Adım 1:* `GET /health` -> Servis sağlığı (`status: UP`)
    - *Adım 2:* `POST /auth/register` -> Yeni öğrenci oluşturma (201 Created)
    - *Adım 3:* `POST /auth/login` -> Giriş yapma ve JWT token elde etme (200 OK)
    - *Adım 4:* `GET /auth/validate` -> Üretilen Bearer token'ın Gateway adına doğrulanması (200 OK)
    - *Adım 5:* `GET /users/{id}` -> Profil sorgulama (Registration Service entegrasyonu)
- **[Önerilen Görsel/Diyagram]:** Hazırlanan Postman koleksiyonunun arayüzü ve sıralı 5 adımlı istek-yanıt akış şeması.
- **[Konuşmacı Notu]:**
  "Şimdi hazırladığımız Postman koleksiyonu üzerinden servisimizin uçtan uca nasıl çalıştığını canlı olarak gösterelim. Koleksiyonumuz projemizin `postman/` klasöründe yer almaktadır. İlk adımda `/health` ucuna istek atarak servisimizin ayakta olduğunu teyit ediyoruz. İkinci adımda Ahmet Yılmaz adında yeni bir öğrenci kaydı oluşturuyoruz; gördüğünüz gibi rol otomatik olarak STUDENT atanıyor ve 201 koduyla kullanıcımız oluşuyor. Üçüncü adımda bu bilgilerle `/auth/login` yapıyoruz ve servisimiz bize imzalı bir JWT token dönüyor. Dördüncü adımda ise aldığımız bu token'ı `/auth/validate` ucuna Bearer başlığıyla gönderiyoruz; servisimiz token'ın geçerli olduğunu, kullanıcı ID'sini ve rolünü başarıyla doğruluyor."

---

### Slayt 12
- **[Slayt Başlığı]:** Java Programlama Dili Analizi ve Kapanış
- **[Sorumlu Kişi]:** Kişi 4 – Yurdanur Çiftçi (Tüm Ekip Adına)
- **[Slaytta Görünecek Kısa Maddeler]:**
  - **Ders Kapsamında Java Değerlendirmesi:**
    - *Güçlü Yönler:* Derleme zamanı tip güvenliği, zengin Spring ekosistemi, kurumsal kararlılık.
    - *Zayıf Yönler:* Boilerplate kod kalabalığı (DTO, getter/setter), JVM bellek ayak izi.
    - *Hata ve Eşzamanlılık:* `@RestControllerAdvice` ile merkezi istisna yönetimi; Tomcat thread havuzu ile stateless eşzamanlılık.
    - *Alternatif Dil Yaklaşımı:* Yeniden başlansaydı, kod satırını yarıya indiren ve yerleşik Null-Safety sunan **Kotlin** seçilebilirdi.
  - **Sonuç:** Güvenli, test edilmiş, konteynerize edilmiş ve entegrasyona hazır kimlik doğrulama servisi.
  - **Teşekkür & Soru - Cevap**
- **[Önerilen Görsel/Diyagram]:** Java ve alternatif modern dillerin (Kotlin/Go) karşılaştırma tablosu ve 'Teşekkür Ederiz / Soru-Cevap' kapanış görseli.
- **[Konuşmacı Notu]:**
  "Son olarak dersimizin 36. bölümü doğrultusunda projemizi Java dili açısından değerlendirecek olursak: Statik tipleme sayesinde modellerimiz ve enum yapımız derleme anında güvenceye alındı; Spring Security kimlik doğrulama süreçlerini hazır ve sağlam sundu. Zayıf yönü ise DTO'lar ve konfigürasyonlar sebebiyle kod hacminin fazla olmasıydı. Eğer projeye sıfırdan başlama şansımız olsaydı, aynı Spring ekosistemini korurken kod kalabalığını ortadan kaldıran ve yerleşik null güvenliği sunan Kotlin dilini tercih ederdik. Grup 2 olarak bizi dinlediğiniz için teşekkür ederiz; sorularınız varsa yanıtlamaktan memnuniyet duyarız."
"""

with open(os.path.join(BASE_DIR, "SUNUM_SLAYTLARI.md"), "w", encoding="utf-8") as f:
    f.write(sunum_slaytlari_content)

print("SUNUM_SLAYTLARI.md successfully written.")
