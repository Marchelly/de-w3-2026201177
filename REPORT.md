# Data Engineering – 3-cü Həftə Hesabatı

**Tələbə:** Nurcan Hacıyeva  
**Tələbə ID:** 2026201177  
**Layihə:** Kinoteatr məlumatlarının analitik emalı  
**Verilənlər bazası:** DuckDB  

## 1. Layihənin təsviri və biznes analizi

Bu layihədə kinoteatrın satış və bilet məlumatlarının analitik emalı üçün ulduz sxemi (Star Schema) qurulmuşdur. Sistem tamaşaçılar, filmlər, filiallar və bilet satışları haqqında məlumatları saxlayır. Məlumatlar vasitəsilə filiallar üzrə gəlirləri, aylıq satış dinamikasını və ən çox satılan filmləri təhlil etmək mümkündür. Həmçinin tamaşaçı məlumatlarının tarixçə dəyişiklikləri SCD Type 2 yanaşması ilə izlənilir.

**Fakt cədvəlinin grain-i:** `fact_events` cədvəlində hər sətir bir bilet satış hadisəsini təmsil edir.

## 2. İstifadə olunan texnologiyalar

- Python
- DuckDB
- SQLAlchemy
- Pandas
- SQL
- Git və GitHub

## 3. İlkin məlumatlar

Layihə üçün tələbə ID-sinə uyğun məlumat generatoru hazırlanmışdır.

| Məlumat cədvəli | Sətir sayı |
|---|---:|
| Tamaşaçılar (`people`) | 800 |
| Filmlər (`items`) | 300 |
| Satış hadisələri (`events`) | 25 000 |
| Dəyişikliklər (`changes`) | 47 |

Layihədə istifadə olunan filiallar:

- Nərimanov
- Səbail
- Yasamal

İlkin CSV faylları Python və SQLAlchemy vasitəsilə DuckDB verilənlər bazasına yüklənmişdir.

## 4. Ulduz sxemi və verilənlər bazası

Analitik sorğular üçün bir fakt cədvəli və dörd ölçü cədvəli yaradılmışdır.

**Fakt cədvəli:**
- `fact_events`

**Ölçü cədvəlləri:**
- `dim_date`
- `dim_person`
- `dim_item`
- `dim_branch`

Cədvəllərdə Primary Key və Foreign Key əlaqələri qurulmuşdur. Məlumatların düzgünlüyünü qorumaq üçün `NOT NULL`, `UNIQUE` və `CHECK` məhdudiyyətlərindən istifadə edilmişdir.

### 4.1. Cədvəllərin sətir sayı

| Cədvəl | Sətir sayı |
|---|---:|
| dim_date | 332 |
| dim_branch | 3 |
| dim_item | 300 |
| dim_person | 847 |
| fact_events | 25 000 |

`dim_person` cədvəlində 800 unikal tamaşaçıya aid tarixçə versiyaları saxlanıldığı üçün sətir sayı 847 olmuşdur.

## 5. SCD Type 2 tətbiqi

Tamaşaçı məlumatlarında baş verən dəyişiklikləri tarixçə şəklində saxlamaq üçün SCD Type 2 tətbiq edilmişdir.

Bu yanaşmada dəyişiklik baş verdikdə əvvəlki qeyd silinmir. Əvvəlki versiyanın `valid_to` tarixi yenilənir və `is_current` dəyəri FALSE edilir. Yeni məlumat isə ayrıca sətir kimi əlavə olunur və cari versiya kimi işarələnir.

Beləliklə, tamaşaçıların əvvəlki və cari məlumatlarını müqayisə etmək mümkündür.

Ən çox versiyaya malik tamaşaçıların müəyyən edilməsi üçün ayrıca SQL sorğusu hazırlanmışdır. Nəticədə `person_id = 230` olan tamaşaçının 2 versiyası olduğu müəyyən edilmişdir.

## 6. Analitik SQL sorğuları

Layihə çərçivəsində altı əsas analitik sorğu hazırlanmış və yoxlanılmışdır.

### 6.1. Filiallar üzrə aylıq satış və gəlir

CTE istifadə edilərək filiallar üzrə aylıq satış hadisələrinin sayı və ümumi gəlir hesablanmışdır.

Nəticədə 11 ay və 3 filial üzrə ümumilikdə 33 nəticə sətri əldə edilmişdir.

### 6.2. Hər ay üzrə ən çox satılan ilk 3 film

Hər ay üzrə filmlərin satış miqdarına əsasən sıralanması üçün `RANK()` pəncərə funksiyasından istifadə edilmişdir.

`RANK()` seçilməsinin səbəbi eyni satış göstəricisinə malik filmlərin eyni reytinq almasını təmin etməkdir. Buna görə sərhəd mövqeyində bərabərlik olduqda nəticədə üçdən çox film görünə bilər.

### 6.3. Filiallar üzrə aylıq gəlir artımı

Aylıq gəlirin əvvəlki ayla müqayisəsi üçün `LAG()` funksiyasından istifadə edilmişdir.

Gəlirin aylıq faiz dəyişməsi hesablanmışdır. İlk ay üçün əvvəlki ayın məlumatı olmadığından artım göstəricisi NULL olur.

Nümunə nəticələr:
- İyun ayında Nərimanov filialında gəlir artımı: 11.40%.
- Sentyabr ayında Yasamal filialında gəlir azalması: 12.67%.

### 6.4. Heç istifadə olunmamış filmlər

Heç bir satış hadisəsində istifadə olunmayan filmləri tapmaq üçün `LEFT JOIN` və `IS NULL` yanaşmasından istifadə edilmişdir.

Sorğunun nəticəsində istifadə olunmamış film tapılmamışdır. Beləliklə, 300 filmin hamısının ən azı bir satış hadisəsində iştirak etdiyi müəyyən edilmişdir.

### 6.5. SCD Type 2 və SCD Type 1 müqayisəsi

Filiallar üzrə gəlirlər SCD Type 2 tarixçə məlumatları və SCD Type 1 cari məlumatları əsasında müqayisə edilmişdir.

| Filial | SCD Type 2 gəliri | SCD Type 1 gəliri | Fərq |
|---|---:|---:|---:|
| Nərimanov | 438848.80 | 442191.21 | 3342.41 |
| Səbail | 421302.58 | 416720.80 | -4581.78 |
| Yasamal | 415054.76 | 416294.13 | 1239.37 |

Nəticələr göstərir ki, tarixçə məlumatları ilə yalnız cari məlumatlardan istifadə edilməklə hesablanan gəlirlər arasında fərqlər mövcuddur.

### 6.6. Sorğuların performans analizi

`fact_events` cədvəlində `person_key` sütunu üzrə qruplaşdırma və filtr tətbiq edən sorğu `EXPLAIN ANALYZE` vasitəsilə yoxlanılmışdır.

İndeks yaradılmadan və yaradıldıqdan sonra əldə edilən nəticələr:

| Göstərici | İndeksdən əvvəl | İndeksdən sonra |
|---|---:|---:|
| İcra müddəti | 0.0071 saniyə | 0.0031 saniyə |

İndeks yaradıldıqdan sonra ölçülən icra müddəti azalmışdır. Lakin hər iki halda Row Groups Scanned göstəricisi eyni olduğundan bu fərqi indeksin qəti performans üstünlüyü kimi qiymətləndirmək olmaz. Ölçmə nəticələri sorğunun icra şəraitindən də asılı ola bilər.

## 7. SQL Injection təhlükəsizlik testi

SQL Injection riskini nümayiş etdirmək üçün filial adı (`branch_name`) əsasında axtarış funksiyası hazırlanmışdır.

İki yanaşma müqayisə edilmişdir:

- İstifadəçi girişinin birbaşa SQL sorğusuna əlavə edildiyi təhlükəli sorğu.
- SQLAlchemy vasitəsilə parametrli və təhlükəsiz sorğu.

Test nəticələri:

| Test | Nəticə sayı |
|---|---:|
| Normal giriş – təhlükəli sorğu | 291 |
| Hücum girişi – təhlükəli sorğu | 847 |
| Normal giriş – parametrli sorğu | 291 |
| Hücum girişi – parametrli sorğu | 0 |

`Nərimanov' OR '1'='1` hücum nümunəsi təhlükəli sorğuda bütün 847 versiyanı qaytarmışdır. Parametrli sorğuda isə bu giriş adi mətn kimi qəbul edilmiş və heç bir nəticə qaytarmamışdır.

Bu test parametrli sorğuların SQL Injection hücumlarından qorunmaq üçün əhəmiyyətini nümayiş etdirmişdir.

## 8. Əlavə SQL imkanlarının yoxlanılması

Tapşırıq çərçivəsində DuckDB-nin iki əlavə imkanı sınaqdan keçirilmişdir.

### 8.1. QUALIFY

`QUALIFY` sintaksisi `RANK()` pəncərə funksiyasının nəticəsinə birbaşa filtr tətbiq etmək üçün istifadə edilmişdir.

Test zamanı iki versiyası olan bütün tamaşaçılar müəyyən edilmişdir. Bu sintaksis pəncərə funksiyalarının nəticələrini filtrləməyi asanlaşdırır.

### 8.2. RANGE()

DuckDB-nin `range()` funksiyası vasitəsilə tarix ardıcıllığı yaradılması yoxlanılmışdır.

Test nəticəsində 1–5 yanvar 2026 tarixləri ardıcıllıqla yaradılmışdır. Bu funksiya tarix ölçüsü kimi cədvəllərin yaradılmasında faydalı ola bilər.

## 9. Layihə faylları və sənədləşmə

Layihədə aşağıdakı əsas fayl və qovluqlar yaradılmışdır:

- `gen_w3.py` – məlumat generatoru.
- `schema.sql` – verilənlər bazası sxemi.
- `src/` – Python yükləmə, transformasiya və təhlükəsizlik kodları.
- `queries/` – analitik SQL sorğuları.
- `screenshots/` – layihənin icrasını təsdiqləyən ekran görüntüləri.
- `DECISIONS.md` – layihə qərarları və alternativlərin izahı.
- `AI_USAGE.md` – süni intellektdən istifadə haqqında məlumat.
- `requirements.txt` – layihənin asılılıqları.

Layihənin Git tarixçəsində mərhələləri əks etdirən mənalı commit-lər yaradılmışdır.

## 10. Nəticə

Bu layihə çərçivəsində kinoteatr məlumatları üçün ulduz sxemi qurulmuş, DuckDB verilənlər bazası yaradılmış və Python/SQLAlchemy vasitəsilə məlumatların yüklənməsi və transformasiyası həyata keçirilmişdir.

SCD Type 2 ilə tarixçə məlumatları saxlanılmış, altı analitik SQL sorğusu hazırlanmış və yoxlanılmışdır. Həmçinin indeks performansı təhlil edilmiş, SQL Injection riski nümayiş etdirilmiş və parametrli sorğularla təhlükəsiz yanaşma tətbiq olunmuşdur.

Əlavə olaraq DuckDB-nin `QUALIFY` və `RANGE()` imkanları sınaqdan keçirilmişdir.

Nəticədə layihə məlumatların analitik emalı, verilənlər bazasının modelləşdirilməsi, SQL sorğuları və məlumat təhlükəsizliyi üzrə praktiki biliklərin tətbiqinə imkan yaratmışdır.