package com.campushub.auth_service.service;

import com.campushub.auth_service.dto.LoginRequest;
import com.campushub.auth_service.dto.LoginResponse;
import com.campushub.auth_service.dto.RegisterRequest;
import com.campushub.auth_service.dto.RegisterResponse;
import com.campushub.auth_service.exception.ApiException;
import com.campushub.auth_service.model.Role;
import com.campushub.auth_service.model.User;
import com.campushub.auth_service.repository.UserRepository;
import com.campushub.auth_service.security.JwtService;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;
import org.springframework.http.HttpStatus;
import org.springframework.security.crypto.password.PasswordEncoder;

import java.util.Map;
import java.util.Optional;

import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.*;

@ExtendWith(MockitoExtension.class)
class AuthServiceTest {

    @Mock
    private UserRepository userRepository;

    @Mock
    private PasswordEncoder passwordEncoder;

    private JwtService jwtService;
    private AuthService authService;
    private User sampleUser;

    @BeforeEach
    void setUp() {
        jwtService = new JwtService("CampusHubSuperSecretKeyForJwtAuthentication2026MustBeLongEnough", 86400000L);
        authService = new AuthService(userRepository, passwordEncoder, jwtService);
        sampleUser = new User("Ahmet Yilmaz", "ahmet@campushub.edu", "encodedPassword", Role.STUDENT);
        sampleUser.setId(1L);
    }

    @Test
    @DisplayName("Basarili kayit: Rol her zaman STUDENT atanmali ve sifre sifrelenmeli")
    void testRegister_Success() {
        RegisterRequest request = new RegisterRequest("Ahmet Yilmaz", "ahmet@campushub.edu", "secret123");

        when(userRepository.existsByEmail("ahmet@campushub.edu")).thenReturn(false);
        when(passwordEncoder.encode("secret123")).thenReturn("encodedPassword");
        when(userRepository.save(any(User.class))).thenReturn(sampleUser);

        RegisterResponse response = authService.register(request);

        assertNotNull(response);
        assertEquals(1L, response.getId());
        assertEquals("Ahmet Yilmaz", response.getName());
        assertEquals("ahmet@campushub.edu", response.getEmail());

        verify(userRepository, times(1)).save(argThat(user ->
                user.getRole() == Role.STUDENT &&
                user.getEmail().equals("ahmet@campushub.edu") &&
                user.getPassword().equals("encodedPassword")
        ));
    }

    @Test
    @DisplayName("Mukerrer e-posta ile kayit: 409 Conflict ApiException firlatilmali")
    void testRegister_DuplicateEmail() {
        RegisterRequest request = new RegisterRequest("Ahmet", "ahmet@campushub.edu", "secret123");

        when(userRepository.existsByEmail("ahmet@campushub.edu")).thenReturn(true);

        ApiException ex = assertThrows(ApiException.class, () -> authService.register(request));
        assertEquals(HttpStatus.CONFLICT, ex.getStatus());
        assertEquals("USER_ALREADY_EXISTS", ex.getErrorCode());
        verify(userRepository, never()).save(any(User.class));
    }

    @Test
    @DisplayName("Basarili giris: Gecerli token ve userId donmeli")
    void testLogin_Success() {
        LoginRequest request = new LoginRequest("ahmet@campushub.edu", "secret123");

        when(userRepository.findByEmail("ahmet@campushub.edu")).thenReturn(Optional.of(sampleUser));
        when(passwordEncoder.matches("secret123", "encodedPassword")).thenReturn(true);

        LoginResponse response = authService.login(request);

        assertNotNull(response);
        assertNotNull(response.getToken());
        assertTrue(response.getToken().length() > 20);
        assertEquals(1L, response.getUserId());
    }

    @Test
    @DisplayName("Hatali sifre ile giris: 401 Unauthorized INVALID_CREDENTIALS firlatilmali")
    void testLogin_InvalidPassword() {
        LoginRequest request = new LoginRequest("ahmet@campushub.edu", "wrongpass");

        when(userRepository.findByEmail("ahmet@campushub.edu")).thenReturn(Optional.of(sampleUser));
        when(passwordEncoder.matches("wrongpass", "encodedPassword")).thenReturn(false);

        ApiException ex = assertThrows(ApiException.class, () -> authService.login(request));
        assertEquals(HttpStatus.UNAUTHORIZED, ex.getStatus());
        assertEquals("INVALID_CREDENTIALS", ex.getErrorCode());
    }

    @Test
    @DisplayName("Bulunamayan kullanici ile giris: 401 Unauthorized INVALID_CREDENTIALS firlatilmali")
    void testLogin_UserNotFound() {
        LoginRequest request = new LoginRequest("bilinmeyen@campushub.edu", "secret123");

        when(userRepository.findByEmail("bilinmeyen@campushub.edu")).thenReturn(Optional.empty());

        ApiException ex = assertThrows(ApiException.class, () -> authService.login(request));
        assertEquals(HttpStatus.UNAUTHORIZED, ex.getStatus());
        assertEquals("INVALID_CREDENTIALS", ex.getErrorCode());
    }

    @Test
    @DisplayName("Kullanici sorgulama: ID ile basarili profil dondurme")
    void testGetUserById_Success() {
        when(userRepository.findById(1L)).thenReturn(Optional.of(sampleUser));

        Map<String, Object> userMap = authService.getUserById(1L);

        assertEquals(1L, userMap.get("id"));
        assertEquals("Ahmet Yilmaz", userMap.get("name"));
        assertEquals("ahmet@campushub.edu", userMap.get("email"));
        assertEquals("STUDENT", userMap.get("role"));
    }

    @Test
    @DisplayName("Kullanici sorgulama bulunamadi: 404 Not Found firlatilmali")
    void testGetUserById_NotFound() {
        when(userRepository.findById(999L)).thenReturn(Optional.empty());

        ApiException ex = assertThrows(ApiException.class, () -> authService.getUserById(999L));
        assertEquals(HttpStatus.NOT_FOUND, ex.getStatus());
        assertEquals("USER_NOT_FOUND", ex.getErrorCode());
    }

    @Test
    @DisplayName("Token dogrulama: Gecerli token ile kullanici bilgileri donmeli")
    void testValidateToken_Success() {
        String token = jwtService.generateToken(sampleUser);

        Map<String, Object> result = authService.validateToken("Bearer " + token);

        assertTrue((Boolean) result.get("valid"));
        assertEquals(1L, result.get("userId"));
        assertEquals("ahmet@campushub.edu", result.get("email"));
        assertEquals("STUDENT", result.get("role"));
    }

    @Test
    @DisplayName("Gecersiz token dogrulama: 401 Unauthorized firlatilmali")
    void testValidateToken_Invalid() {
        String token = "invalid.token";

        ApiException ex = assertThrows(ApiException.class, () -> authService.validateToken(token));
        assertEquals(HttpStatus.UNAUTHORIZED, ex.getStatus());
        assertEquals("INVALID_TOKEN", ex.getErrorCode());
    }
}
