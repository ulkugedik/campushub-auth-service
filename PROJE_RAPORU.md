# CampusHub – User / Authentication Service
## Dönem Projesi Teknik Raporu

**Ders:** Programlama Dilleri  
**Dönem:** 2026-2027 Güz  
**Grup:** Grup 2  
**Tarih:** 22 Kasım 2026  

---

### Ekip Bilgileri ve Görev Dağılımı

| Öğrenci Adı Soyadı | Rolü | Sorumluluk Alanı ve Katkıları |
|---|---|---|
| **Ülkü Gedik** | API Entegrasyonu Sorumlusu | REST controller'lar, servis katmanı, model/repository tasarımı, API sözleşmesi, exception handling. |
| **Elanur Erarslan** | Genel Yönetici ve Cloud Sorumlusu | Proje yönetimi, Git repo organizasyonu, Render bulut dağıtımı, PostgreSQL entegrasyonu. |
| **Zişan Yılmazsoy** | GitHub ve Docker Sorumlusu | Dockerfile optimizasyonu, Docker Compose çoklu konteyner mimarisi, ortam değişkenleri (.env), CI/CD akışı. |
| **Yurdanur Çiftçi** | Postman ve Test Sorumlusu | H2 in-memory test altyapısı, JUnit 5 & Mockito birim testleri, MockMvc entegrasyon testleri, Postman koleksiyonu. |

---

## 1. Giriş ve Proje Özeti

CampusHub, üniversite kampüs yaşamını dijitalleştiren çok paydaşlı bir mikroservis ekosistemidir. Bu ekosistemin merkezinde yer alan **User / Authentication Service (Grup 2)**; kullanıcıların sisteme güvenli şekilde kaydolmasını, şifrelerin endüstri standartlarında saklanmasını, JSON Web Token (JWT) tabanlı oturum yönetimini, token doğrulama hizmetini ve kullanıcı profil sorgulamasını üstlenmektedir.

Servis, mimari açıdan **gevşek bağlı (loosely coupled)** ve **yüksek uyumlu (highly cohesive)** katmanlı mimari prensipleriyle tasarlanmış olup; API Gateway (Grup 1) ve Registration Service (Grup 4) başta olmak üzere diğer tüm kampüs servislerinin güvenli kimlik doğrulama omurgasını oluşturur.

---

## 2. Sistem Mimarisi ve Katmanlı Tasarım

Proje, kurumsal yazılım standartlarına uygun olarak sorumlulukların net ayrıldığı katmanlı bir yapıda geliştirilmiştir:

```text
com.campushub.auth_service
 ├── controller/          # HTTP İstek/Yanıt Yönetimi (AuthController, HealthController)
 ├── service/             # İş Mantığı, Hashleme ve Token Üretimi (AuthService)
 ├── repository/          # Veri Tabanı Soyutlama Katmanı (UserRepository - Spring Data JPA)
 ├── model/               # Veritabanı Varlıkları ve Domain Modeli (User, Role)
 ├── dto/                 # Veri Transfer Nesneleri (RegisterRequest, LoginResponse vb.)
 ├── security/            # Güvenlik Filtreleri ve JWT Yönetimi (SecurityConfig, JwtService)
 └── exception/           # Merkezi Hata Yönetimi (ApiException, GlobalExceptionHandler)
```

### Katman Sorumlulukları:
1. **Controller Katmanı:** Dış dünyadan gelen HTTP isteklerini karşılar, Jakarta Validation ile girdi doğrulaması yapar ve `ResponseEntity<T>` türünde tipli yanıtlar üretir.
2. **Service Katmanı:** İş mantığının, parola şifreleme ve eşleştirme kurallarının, e-posta normalizasyonunun ve token üretim/doğrulama operasyonlarının yürütüldüğü çekirdek katmandır.
3. **Repository Katmanı:** Spring Data JPA kullanılarak veritabanı sorgularını soyutlar. `findByEmail` ve `existsByEmail` gibi türetilmiş sorgularla SQL bağımlılığını en aza indirir.
4. **Security Katmanı:** Spring Security 6 ile tam stateless (durumsuz) oturum yönetimi, BCrypt parola hashleme ve tarayıcı tabanlı frontend entegrasyonu için CORS yapılandırması sunar.

---

## 3. Güvenlik Tasarımı ve Alınan Önlemler

Kimlik doğrulama servisleri saldırganların ilk hedefi olduğundan projede şu güvenlik prensipleri eksiksiz uygulanmıştır:

1. **Parola Güvenliği (BCrypt Hashing):**
   - Parolalar hiçbir koşulda açık metin (plain text) olarak saklanmaz veya loglanmaz.
   - `BCryptPasswordEncoder` (Salt + Hash) kullanılarak gökkuşağı tablosu (rainbow table) ve kaba kuvvet (brute-force) saldırılarına karşı korunmuştur.
   - Parola alt sınırı en az 6 karakter olarak zorunlu kılınmıştır.

2. **Kayıtta Yetki Yükseltme Koruması (Privilege Escalation Prevention):**
   - Dışarıdan açık olan `/auth/register` ucunda kullanıcıların istek gövdesine `role: SYSTEM_ADMIN` yazarak yetki yükseltmesi yapma riski bertaraf edilmiştir.
   - `RegisterRequest` DTO'sundan kontrolsüz rol alanı kaldırılmış; kayıt olan tüm kullanıcılara varsayılan ve güvenli olarak `Role.STUDENT` atanması koda gömülmüştür. Yönetici veya kulüp yöneticisi rolleri yalnızca yetkili iç mekanizmalarla atanabilir.

3. **E-posta Normalizasyonu:**
   - E-posta adresleri büyük/küçük harf ve başta/sondaki boşluklardan arındırılmıştır (`email.trim().toLowerCase()`). Böylece `User@x.com` ile `user@x.com` adreslerinin farklı kullanıcı gibi algılanıp mükerrer hesap veya giriş hatası oluşturması engellenmiştir.

4. **Kullanıcı Bilgisi Sızıntısının Önlenmesi:**
   - Giriş başarısız olduğunda sistem; e-posta mı yoksa parola mı hatalı olduğunu saldırgana açık etmez. Her iki durumda da `401 Unauthorized` ve `"Invalid email or password."` mesajı dönülerek e-posta numaralama (enumeration) saldırıları engellenir.

5. **JWT (JSON Web Token) İmzası ve Doğrulama:**
   - JJWT 0.12.6 kütüphanesi ile HMAC-SHA256 algoritması kullanılarak güvenli anahtarla imzalanır.
   - Token içerisinde `sub` (e-posta), `userId`, `role` ve `name` claim'leri taşınır.
   - Gateway ve diğer mikroservislerin token geçerliliğini anlık sorgulayabilmesi için `/auth/validate` uç noktası kurulmuştur.

6. **CORS (Cross-Origin Resource Sharing):**
   - Tarayıcı üzerinden çalışan frontend uygulamalarının (React / Vite) güvenli iletişim kurabilmesi için `CorsConfigurationSource` tanımlanmıştır.

---

## 4. Tespit Edilen Problemler ve Yapılan İyileştirmeler

Proje geliştirme sürecinde tespit edilen eksiklikler ve uygulanan çözümler aşağıda özetlenmiştir:

| İnceleme Konusu | Önceki Durum (Hatalı / Eksik) | Yapılan Düzeltme (Son Durum) |
|---|---|---|
| **Dosya Konumu** | `application.properties` yanlışlıkla `src/main/java/com/resources/` altındaydı; Maven JAR içine koymuyor, ayarlar okunmuyordu. | Standart `src/main/resources/application.properties` konumuna taşındı. JAR köküne girdiği doğrulandı. |
| **Rol Güvenliği** | `RegisterRequest` içinde `role` serbestti; herkes kendini `SYSTEM_ADMIN` kaydedebiliyordu. | Rol alanı genel kayıttan kaldırıldı; `AuthService` içinde zorunlu `Role.STUDENT` atandı. |
| **Token Doğrulama** | Token üretiliyor fakat doğrulayan hiçbir uç nokta veya servis metodu yoktu. | `JwtService`'e doğrulama/claim metotları ve `GET /auth/validate` endpoint'i eklendi. |
| **Port Uyumsuzluğu** | Dockerfile ve `.env.example` 8082 derken, compose ve render 8002 diyordu. | Tüm yapılandırma dosyaları standart `8002` portunda eşitlendi. |
| **Hata Formatı** | Bozuk JSON (400), mükerrer e-posta (409) ve 500 hataları standart dışı dönüyordu. | `GlobalExceptionHandler` genişletilerek tüm hatalar `{error, message}` formatına bağlandı. |
| **Swagger / Tipler** | `AuthController` raw `ResponseEntity` ve `@SuppressWarnings("rawtypes")` kullanıyordu. | Tipli `ResponseEntity<T>` yapılarak Swagger OpenAPI şemalarının tam çıkması sağlandı. |
| **Test Eksikliği** | Yalnızca veritabanı gerektiren boş `contextLoads` vardı; DB olmadan derleme patlıyordu. | H2 in-memory test profili eklendi. 15 birim ve entegrasyon testi yazılarak %100 başarı sağlandı. |
| **Dokümantasyon** | `README.md` boştu; Postman koleksiyonu yoktu. | Kapsamlı `README.md` ve `postman/` koleksiyonu repoya eklendi. |

---

## 5. API Sözleşmesi ve Mikroservis Entegrasyonu

Servisin CampusHub ekosistemine sunduğu REST uç noktaları:

### 1. `POST /auth/register` (Öğrenci Kaydı)
- **İstek:** `{"name": "string", "email": "string", "password": "string (min 6)"}`
- **Yanıt (201 Created):** `{"id": 1, "name": "...", "email": "..."}`
- **Hatalar:** `400 BAD_REQUEST`, `409 USER_ALREADY_EXISTS`

### 2. `POST /auth/login` (Giriş ve Token Üretimi)
- **İstek:** `{"email": "string", "password": "string"}`
- **Yanıt (200 OK):** `{"token": "JWT_STRING", "userId": 1}`
- **Hatalar:** `400 BAD_REQUEST`, `401 INVALID_CREDENTIALS`

### 3. `GET /auth/validate` (Token Doğrulama - Gateway Entegrasyonu)
- **Başlık:** `Authorization: Bearer <token>` (veya `?token=...` parametresi)
- **Yanıt (200 OK):** `{"valid": true, "userId": 1, "email": "...", "role": "STUDENT"}`
- **Hatalar:** `401 INVALID_TOKEN`

### 4. `GET /users/{id}` (Kullanıcı Profil Bilgisi - Registration Service Entegrasyonu)
- **Yanıt (200 OK):** `{"id": 1, "name": "...", "email": "...", "role": "STUDENT"}`
- **Hatalar:** `404 USER_NOT_FOUND`

### 5. `GET /health` (Sağlık Denetimi)
- **Yanıt (200 OK):** `{"service": "auth-service", "status": "UP", "version": "1.0.0"}`

---

## 6. Test ve Kalite Güvencesi

Projede bağımlılıkları izole eden, hızlı ve güvenilir bir test piramidi kurulmuştur:

1. **İn-Memory H2 Test Veritabanı:**
   - Testlerin yerel veya CI/CD ortamında harici bir PostgreSQL servisine bağımlı kalmadan çalışabilmesi için `src/test/resources/application.properties` altında H2 bellek içi veritabanı yapılandırılmıştır.
2. **Birim Testleri (`AuthServiceTest` - 9 Test):**
   - Mockito kütüphanesi ile veritabanı ve şifreleyici taklit edilerek; başarılı kayıt, mükerrer e-posta (409 fırlatılması), başarılı giriş, geçersiz şifre (401), kullanıcı bulunamadı (401), profil sorgulama ve token doğrulama mantığı %100 izole test edilmiştir.
3. **Entegrasyon Testleri (`AuthControllerTest` - 5 Test):**
   - `@SpringBootTest` ve `MockMvc` kullanılarak HTTP seviyesinde uçtan uca testler yapılmıştır:
     - Health endpoint kontrolü,
     - Kayıt ol -> Giriş yap -> Token al -> Token doğrula tam akışı,
     - Jakarta validation hataları (geçersiz e-posta, kısa şifre),
     - Geçersiz token ile yetkisiz erişim kontrolü.
4. **Sonuç:** `mvn test` komutuyla 15 testin tamamı **0 hata ve 0 başarısızlıkla** (`BUILD SUCCESS`) sonuçlanmaktadır.

---

## 7. Dağıtım ve Konteynerleştirme (DevOps)

- **Dockerfile:** Çok aşamalı (multi-stage build) mimariyle optimize edilmiş, `eclipse-temurin:17-jre-alpine` tabanlı hafif bir imaj üretilmiştir. Konteyner sağlığı için `/health` ucunu dinleyen `HEALTHCHECK` eklenmiştir.
- **Docker Compose:** Servis ve PostgreSQL 15 veritabanını `campushub-net` ortak köprüsünde birbirine bağlar. Tek komutla (`docker compose up --build -d`) tüm ortam ayağa kalkar.
- **Render Dağıtımı:** `render.yaml` dosyası ile bulut ortamında otomatik derleme ve dağıtım tanımlanmıştır.

---

## 8. Ekip Beyanı ve Bireysel Katkılar

Ders dokümanı gereğince ekip üyelerinin projeye fiili katkıları şöyledir:

- **Ülkü Gedik:** Servisin iş mantığı katmanını, DTO modellerini, JWT servis mantığını, OpenAPI tanımlarını geliştirmiş; Grup 1 (Gateway) ve Grup 4 (Registration Service) ile API sözleşme entegrasyonunu yürütmüştür.
- **Elanur Erarslan:** Git reposu mimarisini ve branch yapısını yönetmiş, Spring Boot iskeletini oluşturmuş, Render bulut platformu dağıtımını ve PostgreSQL bağlantısını koordine etmiştir.
- **Zişan Yılmazsoy:** Dockerfile imajını Java 17 Temurin ve HEALTHCHECK ile modernize etmiş, `.env.example` ve port uyumsuzluklarını gidermiş, `docker-compose.yml` orkestrasyonunu tamamlamıştır.
- **Yurdanur Çiftçi:** H2 bellek içi test altyapısını kurmuş, AuthService birim testlerini ve MockMvc API entegrasyon testlerini yazmış, tüm sistemi kapsayan Postman koleksiyonunu hazırlamıştır.

---

## 9. Java Programlama Dili Değerlendirmesi (Bölüm 36 Yanıtları)

Ders dokümanının 36. bölümünde yer alan programlama dilleri değerlendirme sorularına projemiz özelindeki teknik yanıtlar:

### S1: Dilin güçlü yönleri nelerdir?
- **Statik Tip Güvenliği:** Derleme zamanında tip hatalarını (Role enum, DTO tipleri, dönüş tipleri) yakalayarak çalışma zamanı çökmelerini önler.
- **Olgun Ekosistem:** Spring Boot ve Spring Security ekosistemi; endüstri standardı kimlik doğrulama, BCrypt hashleme, JPA/Hibernate ORM ve Jakarta Bean Validation gibi kritik araçları güvenilir ve entegre biçimde sunar.
- **Performans ve Kararlılık:** JVM'in JIT derleyicisi ve gelişmiş Garbage Collector mekanizmaları, yüksek trafikli kurumsal servislerde kararlı çalışma sağlar.

### S2: Dilin zayıf yönleri nelerdir?
- **Kod Kalabalığı (Boilerplate):** DTO'lar, getter/setter metotları ve konfigürasyon sınıfları diğer dillere (ör. Python) kıyasla daha fazla kod yazılmasını gerektirir.
- **Büyüklük ve Açılış Süresi:** JVM'in başlama süresi (cold start) ve bellek (RAM) tüketimi, interpreted dillere veya Go gibi dillerle derlenen ikili dosyalara göre daha yüksektir.
- **Aşırı Soyutlama Riski:** Spring'in arka plandaki sihirli anotasyonları (AutoConfiguration), dosya yolu hataları gibi durumların sessizce gözden kaçmasına sebep olabilir.

### S3: Diğer gruplarla (Python/FastAPI, C# .NET) farklar nelerdir?
- Python/FastAPI kullanan gruplar dinamik tipleme ve Pydantic sayesinde daha az satırla hızlı prototip üretmiştir; ancak Java derleme zamanı tip garantisi sunar.
- C# kullanan Grup 4 (Registration Service) mimari ve sözdizimi olarak Java'ya en yakın gruptur; her iki ekosistem de kurumsal mikroservisler için güçlü bağımlılık enjeksiyonu (DI) ve katmanlı mimari desenlerini destekler.

### S4: Statik tiplemenin projeye etkisi nedir?
- Kod tabanındaki nesne transferlerinde (User, Role, DTO'lar) tip uyumsuzluğu derleme anında engellenmiştir. Ancak REST API dış dünyadan JSON aldığı için çalışma zamanında `@Valid`, `@NotBlank`, `@Email` gibi bean doğrulama anotasyonları ile desteklenmesi zorunlu olmuştur.

### S5: Hata yönetimi (Exception Handling) yaklaşımı nasıldır?
- İstisna tabanlıdır (Exception-driven). Checked exception yerine modern Spring pratiği olan `RuntimeException`'dan türetilen `ApiException` tercih edilmiştir.
- `@RestControllerAdvice` ve `GlobalExceptionHandler` ile tüm sistem hataları tek bir noktada yakalanıp standart `{error, message}` JSON formatına dönüştürülmektedir.

### S6: Null değerler ve güvenlik nasıl yönetilmiştir?
- Java'da `null` referanslar hala mümkün olsa da, Spring Data JPA tarafında `Optional<User>` kullanılarak null kontrolleri modern `orElseThrow()` desenine bağlanmıştır.
- User nesnesi oluşturucusunda rol parametresi null gelirse varsayılan olarak `Role.STUDENT` atanması güvenceye alınmıştır.

### S7: Paket ve bağımlılık yönetimi nasıl sağlanmıştır?
- Maven (`pom.xml`) kullanılmıştır. `spring-boot-starter-parent` sayesinde uyumlu kütüphane sürümleri merkezi olarak yönetilmiştir.
- `mvnw` (Maven Wrapper) kullanılarak ekibin tüm üyelerinin ve Docker konteynerinin bilgisayarda kurulu Maven sürümünden bağımsız aynı ortamda derleme yapması sağlanmıştır.

### S8: Eşzamanlılık (Concurrency) nasıl ele alınmıştır?
- Gömülü Apache Tomcat sunucusu, her gelen HTTP isteğini ayrı bir thread (iş parçacığı) üzerinde çok kanallı (multi-threaded) olarak işler.
- Servis stateless (durumsuz) tasarlandığı için thread'ler arası durum paylaşımı yoktur. Aynı e-postayla eşzamanlı iki kayıt denemesi durumunda veritabanı benzersizlik kısıtı devreye girer ve `DataIntegrityViolationException` ile 409 Conflict olarak yönetilir.

### S9: Yeniden başlansaydı farklı bir dil seçilir miydi?
- **Kotlin** güçlü bir alternatif olabilirdi. Çünkü Kotlin; aynı JVM ve Spring Boot ekosistemini kullanırken, veri sınıfları (`data class`) ile tüm DTO ve getter/setter kalabalığını ortadan kaldırır ve dilde yerleşik **Null-Safety** sunarak kod satır sayısını yarıya indirirdi.
