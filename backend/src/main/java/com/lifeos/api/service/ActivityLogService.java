package com.lifeos.api.service;

import com.lifeos.api.model.ActivityLog;
import com.lifeos.api.model.User;
import com.lifeos.api.repository.ActivityLogRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.scheduling.annotation.Async;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import java.util.List;

@Service
public class ActivityLogService {

    @Autowired
    private ActivityLogRepository activityLogRepository;

    @Autowired
    private com.lifeos.api.repository.UserRepository userRepository;

    @Async
    @Transactional
    public void logActivity(User user, String action, String details) {
        try {
            ActivityLog log = new ActivityLog(user, action, details);
            activityLogRepository.save(log);
        } catch (Exception e) {
            // Non-critical background telemetry
        }
    }

    @Async
    @Transactional
    public void logActivityByUserId(Long userId, String action, String details) {
        try {
            userRepository.findById(userId).ifPresent(user -> {
                ActivityLog log = new ActivityLog(user, action, details);
                activityLogRepository.save(log);
            });
        } catch (Exception e) {
            // Non-critical background telemetry
        }
    }

    public List<ActivityLog> getRecentLogs(User user) {
        return activityLogRepository.findTop20ByUserOrderByCreatedAtDesc(user);
    }
}
