# Texniki Qərarlar – 3-cü Həftə Data Engineering

**Tələbə ID:** 2026201177  
**Sahə:** Kinoteatr  
**Layihə:** 3-cü həftə – Data Engineering

## 1. Fakt cədvəlinin məlumat səviyyəsi (Grain)

**Qərar:** `fact_events` cədvəlində hər bir sətir bir bilet satış hadisəsini təmsil edir.

Hər bir qeyd tamaşaçı, film, filial, tarix, bilet sayı, vahid qiymət və ümumi gəlir məlumatlarını saxlayır.

**Nəzərdən keçirilən alternativ:** Hər tamaşaçı və ay üzrə bir sətir saxlamaq.

**Alternativin seçilməmə səbəbi:** Bu yanaşma ayrı-ayrı satış hadisələrinin detallarını itirərdi. Hər satış hadisəsinin ayrıca saxlanılması daha ətraflı təhlil aparmağa imkan verir.

## 2. Süni (Surrogate) açarlar

**Qərar:** Ölçü cədvəllərində `person_key`, `item_key`, `branch_key` və `date_key` kimi unikal tam ədəd açarlardan istifadə edilmişdir.

**Nəzərdən keçirilən alternativ:** Təbii açarlardan (Natural Keys) birbaşa əsas və xarici açar kimi istifadə etmək.

**Alternativin seçilməmə səbəbi:** Təbii açarlar dəyişə və biznes məlumatlarından asılı ola bilər. Süni açarlar sabit əlaqələr yaradır və tarixi məlumatların idarə edilməsini asanlaşdırır.

## 3. Dəyişən ölçülərin idarə edilməsi (SCD Type 2)

**Qərar:** `dim_person` cədvəlində SCD Type 2 tətbiq edilmişdir.

Tamaşaçının filialı və ya planı dəyişdikdə əvvəlki məlumat silinmir, yeni versiya yaradılır. Bunun üçün `valid_from`, `valid_to` və `is_current` sütunlarından istifadə olunur.

**Nəzərdən keçirilən alternativ:** SCD Type 1 – əvvəlki məlumatın yenisi ilə əvəz edilməsi.

**Alternativin seçilməmə səbəbi:** SCD Type 1 əvvəlki məlumatları saxlamır. SCD Type 2 isə dəyişikliklərin tarixçəsini qoruyur və keçmiş dövrlər üzrə təhlil aparmağa imkan verir.

## 4. Verilənlər bazasının seçilməsi

**Qərar:** Analitik sorğuların icrası üçün DuckDB seçilmişdir.

**Nəzərdən keçirilən alternativ:** SQLite.

**Alternativin seçilməmə səbəbi:** DuckDB analitik əməliyyatlar üçün əlverişlidir. CTE, pəncərə funksiyaları və EXPLAIN ANALYZE kimi imkanları təqdim edir.

## 5. SQL Injection hücumundan qorunma

**Qərar:** Verilənlər bazası əməliyyatlarında SQLAlchemy parametrli sorğularından istifadə edilmişdir.

**Nəzərdən keçirilən alternativ:** SQL sorğularının istifadəçi məlumatları ilə birbaşa mətn birləşdirməsi vasitəsilə yaradılması.

**Alternativin seçilməmə səbəbi:** Mətn birləşdirməsi SQL Injection hücumlarına şərait yarada bilər. Parametrli sorğular istifadəçi məlumatlarını icra olunan SQL kodundan ayırır və təhlükəsizliyi artırır.