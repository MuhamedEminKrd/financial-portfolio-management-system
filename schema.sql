-- Özel Tiplerin (ENUM) oluşturulması
CREATE TYPE varlik_tipi_enum AS ENUM ('NakitVarlik', 'HisseSenedi', 'KriptoVarlik');
CREATE TYPE islem_tipi_enum AS ENUM ('Alis', 'Satis');

-- 1. Kullanıcılar Tablosu
CREATE TABLE Kullanicilar (
    id SERIAL PRIMARY KEY,
    ad_soyad VARCHAR(100) NOT NULL,
    email VARCHAR(150) UNIQUE NOT NULL,
    olusturulma_tarihi TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 2. Cüzdan Tablosu
-- Bir kullanıcının cüzdanının genel yapısını tutar.
CREATE TABLE Cuzdan (
    id SERIAL PRIMARY KEY,
    user_id INT NOT NULL REFERENCES Kullanicilar(id) ON DELETE CASCADE,
    toplam_bakiye DECIMAL(15, 2) DEFAULT 0.0,
    yaratilma_tarihi TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 3. Varlıklar Tablosu (Base Class'ın karşılığı)
-- Portföydeki aktif stok varlık durumunu tutar (Farklı tipler tek tabloda barınır)
CREATE TABLE Varliklar (
    id SERIAL PRIMARY KEY,
    cuzdan_id INT NOT NULL REFERENCES Cuzdan(id) ON DELETE CASCADE,
    varlik_tipi varlik_tipi_enum NOT NULL,  -- Polymorphism (Çok biçimlilik) yansıması
    isim VARCHAR(50) NOT NULL,
    sembol VARCHAR(20) NOT NULL,
    miktar DECIMAL(18, 8) NOT NULL,         -- Kripto varlıklar için ondalık hassasiyet 8 bırakıldı
    alis_fiyati DECIMAL(18, 8) NOT NULL,    -- BTC gibi kırılımlı varlık alımları için detaylı miktar
    guncelleme_tarihi TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 4. İşlem Geçmişi (Logs) Tablosu
-- Hangi varlığın, ne zaman, hangi işlem (Alış/Satış) gördüğünün takibi (Audit logs)
CREATE TABLE IslemGecmisi (
    id SERIAL PRIMARY KEY,
    varlik_id INT NOT NULL REFERENCES Varliklar(id) ON DELETE CASCADE,
    islem_tipi islem_tipi_enum NOT NULL,
    gerceklesen_fiyat DECIMAL(18, 8) NOT NULL,
    islem_miktari DECIMAL(18, 8) NOT NULL,
    tarih TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- --- INDEX'LER (Performans Optimizasyonları) ---
-- Cüzdana ait varlıkların hızlı dönmesi / hesaplanması için endeksleme gereklidir
CREATE INDEX idx_varlik_cuzdan ON Varliklar(cuzdan_id);
-- Dashboard zaman çubuğu filtrelemesi için tarih endeksi
CREATE INDEX idx_islem_tarih ON IslemGecmisi(tarih);
