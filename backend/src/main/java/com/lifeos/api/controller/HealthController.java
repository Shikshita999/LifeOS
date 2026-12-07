package com.lifeos.api.controller;

import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import java.time.Instant;
import java.util.HashMap;
import java.util.Map;

@RestController
@RequestMapping
public class HealthController {

    /**
     * Ultra-lightweight zero-database health probe.
     * Used by Render, uptime monitors, and frontend pre-warming probes.
     */
    @GetMapping({"/health", "/api/health"})
    public ResponseEntity<Map<String, Object>> health() {
        Map<String, Object> status = new HashMap<>();
        status.put("status", "UP");
        status.put("service", "lifeos-backend");
        status.put("timestamp", Instant.now().toString());
        return ResponseEntity.ok(status);
    }
}
