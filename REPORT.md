# Data Engineering – 3-cü Həftə Hesabatı

**Tələbə:** Nurcan Hacıyeva  
**Tələbə ID:** 2026201177  
**Layihə:** Kinoteatr məlumatlarının analitik emalı  
**Verilənlər bazası:** DuckDB

## 1. Layihənin məqsədi

Bu layihənin məqsədi kinoteatr sahəsinə aid məlumatların emalı, ölçü və fakt cədvəllərindən ibarət Star Schema modelinin qurulması, məlumatların verilənlər bazasına yüklənməsi və analitik SQL sorğularının hazırlanmasıdır.

Layihədə tamaşaçılar, filmlər, filiallar, satış hadisələri və dəyişiklik tarixçəsi üzrə məlumatlardan istifadə edilmişdir.

## 2. İstifadə olunan texnologiyalar

- Python
- DuckDB
- SQLAlchemy
- Pandas
- SQL
- VS Code
- PowerShell

## 3. Məlumatların həcmi

Layihədə istifadə olunan ilkin məlumatlar:

| Məlumat cədvəli | Sətir sayı |
|---|---:|
| raw_people | 800 |
| raw_items | 300 |
| raw_events | 25 000 |
| raw_changes | 47 |

## 4. Verilənlər bazasının strukturu

Layihədə Star Schema arxitekturası qurulmuşdur.

**Ölçü cədvəlləri:**
- `dim_date` – tarix məlumatları
- `dim_person` – tamaşaçı məlumatları və dəyişiklik tarixçəsi
- `dim_item` – film məlumatları
- `dim_branch` – filial məlumatları

**Fakt cədvəli:**
- `fact_events` – satış hadisələri, bilet sayı və gəlir məlumatları

Cədvəllər arasında əsas və xarici açarlar vasitəsilə əlaqələr yaradılmışdır. Məlumatların düzgünlüyünü qorumaq üçün NOT NULL və CHECK məhdudiyyətlərindən istifadə edilmişdir.

## 5. Transformasiya və yükləmə nəticələri

İlkin CSV məlumatları Python və SQLAlchemy vasitəsilə verilənlər bazasına yüklənmiş, daha sonra ölçü və fakt cədvəlləri yaradılaraq doldurulmuşdur.

Yükləmədən sonra əldə edilən nəticələr:

| Cədvəl | Sətir sayı |
|---|---:|
| dim_date | 332 |
| dim_branch | 3 |
| dim_item | 300 |
| dim_person | 847 |
| fact_events | 25 000 |

`dim_person` cədvəlində SCD Type 2 tətbiq edilmişdir. Nəticədə 800 ilkin tamaşaçı məlumatı 847 versiyaya çevrilmişdir.

## 6. Analitik SQL sorğuları

Layihədə aşağıdakı analitik sorğular hazırlanmış və uğurla icra edilmişdir:

1. **Aylıq gəlir və satışların təhlili:** Filiallar üzrə aylıq satış hadisələrinin, bilet sayının və gəlirin hesablanması.
2. **Ən çox satılan filmlər:** Hər ay üzrə ilk üç film `RANK()` pəncərə funksiyası ilə müəyyən edilmişdir.
3. **Aylıq gəlir artımı:** Filiallar üzrə əvvəlki ayın gəliri `LAG()` funksiyası vasitəsilə müqayisə edilmiş və artım faizi hesablanmışdır.
4. **İstifadə olunmayan filmlər:** LEFT JOIN əsasında Anti-Join sorğusu hazırlanmışdır. Nəticədə istifadə olunmayan film müəyyən edilməmişdir.
5. **SCD Type 1 və SCD Type 2 müqayisəsi:** Tarixi və cari filial məlumatlarına əsasən gəlir fərqləri hesablanmışdır.
6. **Sorğu performansının təhlili:** EXPLAIN ANALYZE vasitəsilə indeksdən əvvəlki və sonrakı icra planları müqayisə edilmişdir.

### SCD müqayisəsinin nəticələri

| Filial | SCD2 gəliri | SCD1 gəliri | Fərq |
|---|---:|---:|---:|
| Nərimanov | 438848.80 | 442191.21 | 3342.41 |
| Səbail | 421302.58 | 416720.80 | -4581.78 |
| Yasamal | 415054.76 | 416294.13 | 1239.37 |

Nəticələr göstərir ki, tamaşaçıların filial dəyişiklikləri gəlirin filiallar üzrə bölgüsünə təsir edir.

## 7. İndeks və performans müqayisəsi

`fact_events` cədvəlində `person_key` sütunu üzrə indeks yaradılmışdır.

| Göstərici | İndekssiz | İndekslə |
|---|---:|---:|
| İcra vaxtı | 0.0071 saniyə | 0.0031 saniyə |

İkinci ölçmədə sorğunun icra vaxtı azalmışdır. Lakin hər iki halda skan edilən Row Groups göstəricisi 0/1 olduğundan bu nəticə indeksin performansa təsirini qəti şəkildə sübut etmir.

## 8. SQL Injection təhlükəsizlik testi

SQL Injection riskini nümayiş etdirmək üçün iki fərqli yanaşma yoxlanılmışdır:

- Birbaşa mətn birləşdirməsi ilə yaradılmış təhlükəli SQL sorğusu.
- SQLAlchemy vasitəsilə parametrli və təhlükəsiz SQL sorğusu.

`100 OR 1=1` hücum nümunəsi təhlükəli sorğuda 847 sətir qaytarmış, parametrli sorğuda isə SQL kodu kimi icra edilməmişdir.

Bu test parametrli sorğulardan istifadənin əhəmiyyətini göstərmişdir.

## 9. SCD Type 2 üzrə əlavə təhlil

Ən çox versiyası olan tamaşaçını müəyyən etmək üçün əlavə SQL sorğusu hazırlanmışdır.

**Nəticə:**
- Tamaşaçı ID: 230
- Ad: tamaşaçı_230
- Versiya sayı: 2

## 10. Nəticə

Layihə çərçivəsində kinoteatr məlumatları əsasında analitik verilənlər bazası yaradılmış, Star Schema modeli qurulmuş, məlumatlar Python və SQLAlchemy vasitəsilə yüklənmişdir.

SCD Type 2, analitik SQL funksiyaları, SQL Injection təhlükəsizlik testi və indeks performansının müqayisəsi həyata keçirilmişdir.

Nəticədə məlumatların modelləşdirilməsi, emalı, analitik sorğuların hazırlanması və verilənlər bazasının təhlükəsiz istifadəsi üzrə praktiki biliklər əldə edilmişdir.