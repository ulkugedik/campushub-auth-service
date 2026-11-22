# CampusHub – User / Authentication Service

CampusHub platformu için geliştirilmiş **Kullanıcı Kayıt, Giriş ve Kimlik Doğrulama (Authentication & Authorization)** mikroservisidir.

Bu servis; kullanıcı kayıtlarının güvenli bir şekilde alınmasını, parolaların endüstri standardı BCrypt ile hashlenmesini, JWT (JSON Web Token) tabanlı oturum yönetimi sağlanmasını, token doğrulama işlemlerini ve kullanıcı profil sorgulamasını gerçekleştirir.

---

## 🚀 Teknolojiler ve Bağımlılıklar

- **Java 17** (LTS)
- **Spring Boot 3.4.3**
  - Spring Web (RESTful API & MVC)
  - Spring Data JPA (Hibernate ORM)
  - Spring Security (Stateless, BCrypt password hashing, CORS)
  - Spring Validation (Jakarta Bean Validation)
- **PostgreSQL 15** (Üretim ve Docker ortamı veritabanı)
- **H2 Database** (Test ortamı için bellek içi veritabanı)
- **JJWT 0.12.6** (io.jsonwebtoken: API, Impl, Jackson)
- **springdoc-openapi 2.8.5** (Swagger UI ve OpenAPI 3 dokümantasyonu)
- **Docker & Docker Compose** (Konteynerleştirme ve çoklu servis orkestrasyonu)
- **JUnit 5 & Mockito** (Birim ve Entegrasyon testleri)

---

## 🏗️ Katmanlı Mimari (Layered Architecture)

Proje, sorumlulukların ayrılığı (Separation of Concerns) ilkesine göre katmanlara ayrılmıştır:

```text
com.campushub.auth_service
├── controller/          # REST uç noktaları (AuthController, HealthController)
├── service/             # İş mantığı ve güvenlik doğrulamaları (AuthService)
├── repository/          # Veritabanı erişim katmanı (UserRepository - Spring Data JPA)
├── model/               # Veritabanı varlıkları ve Enum'lar (User, Role)
├── dto/                 # İstek ve yanıt veri transfer nesneleri (RegisterRequest, LoginResponse vb.)
├── security/            # Güvenlik ve JWT yönetimi (SecurityConfig, JwtService)
└── exception/           # Ortak hata yakalama ve formatlama (ApiException, GlobalExceptionHandler)
```

---

## 🔒 Güvenlik Özellikleri

1. **Parola Güvenliği:** Parolalar hiçbir zaman açık metin (plain text) olarak saklanmaz. `BCryptPasswordEncoder` ile tek yönlü hashlenir.
2. **Kayıtta Rol Yükseltme Koruması:** Genel kayıt uç noktasından (`/auth/register`) gelen tüm kullanıcılar otomatik olarak `STUDENT` rolü ile kaydedilir. `SYSTEM_ADMIN` veya `CLUB_ADMIN` rol yükseltme açığı engellenmiştir.
3. **E-posta Normalizasyonu:** Kayıt ve giriş isteklerinde e-postalar küçük harfe dönüştürülüp (`toLowerCase()`) boşluklardan arındırılır (`trim()`).
4. **JWT Doğrulama:** Üretilen token'lar kullanıcı ID'si (`userId`), rolü (`role`), adı (`name`) ve e-postasını (`sub`) claim olarak taşır. Token doğrulama (`/auth/validate`) uç noktası ile Gateway ve diğer servisler token kontrolü yapabilir.
5. **CORS Desteği:** Modern web frontend uygulamalarının (React, Vite vb.) tarayıcı üzerinden güvenli iletişim kurabilmesi için CORS yapılandırılmıştır.
6. **Ortak Hata Formatı:** Tüm validasyon, kimlik doğrulama, bozuk JSON ve sunucu hataları tek tip formatta döner:
   ```json
   {
       "error": "HATA_KODU",
       "message": "Açıklayıcı hata mesajı"
   }
   ```

---

## 📡 API Uç Noktaları (Endpoints)

| Metot | Uç Nokta | Açıklama | Başarılı Yanıt | Hata Yanıtları |
|---|---|---|---|---|
| `POST` | `/auth/register` | Yeni öğrenci kaydı oluşturur | `201 Created` | `400 BAD_REQUEST`<br>`409 USER_ALREADY_EXISTS` |
| `POST` | `/auth/login` | Giriş yapar ve JWT token döner | `200 OK` | `400 BAD_REQUEST`<br>`401 INVALID_CREDENTIALS` |
| `GET` | `/auth/validate` | Token geçerliliğini ve claim'lerini doğrular | `200 OK` | `401 INVALID_TOKEN` |
| `GET` | `/users/{id}` | ID ile kullanıcı profil bilgilerini getirir | `200 OK` | `404 USER_NOT_FOUND` |
| `GET` | `/health` | Servis sağlık durumunu döner | `200 OK` | – |
| `GET` | `/swagger-ui.html` | Swagger UI arayüzü | `200 OK` | – |
| `GET` | `/v3/api-docs` | OpenAPI 3 JSON şeması | `200 OK` | – |

### Örnek İstek & Yanıtlar

#### 1. Kayıt Olma (`POST /auth/register`)
**İstek Gövdesi:**
```json
{
  "name": "Ahmet Yılmaz",
  "email": "ahmet@campushub.edu",
  "password": "password123"
}
```
**Başarılı Yanıt (201 Created):**
```json
{
  "id": 1,
  "name": "Ahmet Yılmaz",
  "email": "ahmet@campushub.edu"
}
```

#### 2. Giriş Yapma (`POST /auth/login`)
**İstek Gövdesi:**
```json
{
  "email": "ahmet@campushub.edu",
  "password": "password123"
}
```
**Başarılı Yanıt (200 OK):**
```json
{
  "token": "eyJhbGciOiJIUzI1NiJ9...",
  "userId": 1
}
```

#### 3. Token Doğrulama (`GET /auth/validate`)
**İstek Başlığı:**
```http
Authorization: Bearer eyJhbGciOiJIUzI1NiJ9...
```
**Başarılı Yanıt (200 OK):**
```json
{
  "valid": true,
  "userId": 1,
  "email": "ahmet@campushub.edu",
  "role": "STUDENT"
}
```

---

## ⚙️ Ortam Değişkenleri (Environment Variables)

| Değişken Adı | Varsayılan Değer | Açıklama |
|---|---|---|
| `SERVER_PORT` | `8002` | Servisin dinleyeceği port |
| `DB_URL` / `SPRING_DATASOURCE_URL` | `jdbc:postgresql://localhost:5432/auth_db` | PostgreSQL bağlantı adresi |
| `DB_USERNAME` / `DB_USER` | `postgres` | Veritabanı kullanıcı adı |
| `DB_PASSWORD` | `postgres` | Veritabanı şifresi |
| `SPRING_JPA_HIBERNATE_DDL_AUTO` | `update` | Hibernate DDL modu |
| `JWT_SECRET` | *(Varsayılan gizli anahtar)* | JWT imzalama anahtarı (en az 256 bit) |
| `JWT_EXPIRATION` | `86400000` | Token geçerlilik süresi (milisaniye cinsinden - varsayılan 24 saat) |

---

## 🛠️ Kurulum ve Çalıştırma

### 1. Ön Gereksinimler
- Java 17+
- Maven (veya projede bulunan `./mvnw`)
- Docker & Docker Compose (isteğe bağlı)

### 2. Docker Compose ile Çalıştırma (Önerilen)
PostgreSQL veritabanı ve `auth-service` tek komutla birlikte ayağa kalkar:

```bash
docker compose up --build -d
```
Servis ayağa kalktığında `http://localhost:8002/health` adresinden durumu kontrol edebilirsiniz.

### 3. Yerel Ortamda Çalıştırma (Maven)
Yerel PostgreSQL veritabanınızı başlattıktan sonra:

```bash
# Windows
.\mvnw.cmd spring-boot:run

# Linux / macOS
./mvnw spring-boot:run
```

---

## 🧪 Testlerin Çalıştırılması

Projede hem birim (unit) hem de MockMvc entegrasyon (integration) testleri bulunmaktadır. Testler harici bir veritabanı gerektirmeden bellek içi **H2** veritabanı ile izole şekilde koşar:

```bash
# Windows
.\mvnw.cmd test

# Linux / macOS
./mvnw test
```

---

## 📬 Postman Test Koleksiyonu

Tüm uç noktalar için hazır Postman koleksiyonu projenin `postman/` klasöründe yer almaktadır:
- `postman/campushub-auth-service.postman_collection.json`

Koleksiyonu Postman'e aktararak (Import) tek tıkla Health Check, Kayıt, Giriş, Token Doğrulama ve Kullanıcı Sorgulama akışını test edebilirsiniz.
