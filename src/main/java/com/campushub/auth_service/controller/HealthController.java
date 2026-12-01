package com.campushub.auth_service.controller;

import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;

import java.util.HashMap;
import java.util.Map;

@RestController
public class HealthController {

    @GetMapping("/")
    public ResponseEntity<Object> root() {
        Map<String, String> response = new HashMap<>();
        response.put("service", "auth-service");
        response.put("status", "UP");
        response.put("version", "1.0.0");
        response.put("docs", "/swagger-ui.html");
        return ResponseEntity.ok(response);
    }

    @GetMapping("/favicon.ico")
    public ResponseEntity<Void> favicon() {
        return ResponseEntity.noContent().build();
    }

    @GetMapping("/health")
    public ResponseEntity<Object> health() {
        Map<String, String> response = new HashMap<>();
        response.put("service", "auth-service");
        response.put("status", "UP");
        response.put("version", "1.0.0");
        return ResponseEntity.ok(response);
    }
}