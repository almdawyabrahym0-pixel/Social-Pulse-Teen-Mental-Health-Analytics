CREATE VIEW vw_SocialMedia_MentalHealth_Analysis AS
SELECT 
    platform_usage,
    -- إحصائيات الاستخدام
    COUNT(*) AS total_user_count,
    ROUND(AVG(daily_social_media_hours), 2) AS avg_daily_usage,
    
    -- إحصائيات الصحة النفسية
    ROUND(AVG(stress_level), 2) AS avg_stress_level,
    ROUND(AVG(anxiety_level), 2) AS avg_anxiety_level,
    ROUND(AVG(depression_label), 2) AS avg_depression_score,
    
    -- إحصائيات النوم
    ROUND(AVG(sleep_hours), 2) AS avg_sleep_hours,
    ROUND(AVG(screen_time_before_sleep), 2) AS avg_screen_before_sleep,
    
    -- نسبة المستخدمين اللي بيقضوا وقت مفرط (أكثر من 5 ساعات)
    SUM(CASE WHEN daily_social_media_hours > 5 THEN 1 ELSE 0 END) AS high_usage_users,
    
    -- حساب النسبة المئوية للمستخدمين المفرطين
    ROUND(CAST(SUM(CASE WHEN daily_social_media_hours > 5 THEN 1 ELSE 0 END) AS FLOAT) / COUNT(*) * 100, 2) AS pct_high_usage
FROM Teen_Mental_Health
GROUP BY platform_usage;
