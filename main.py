from abc import ABC, abstractmethod
from typing import List, Dict, Any

# 1. INTERFACE (Arayüz)
class IHesaplanabilir(ABC):
    @abstractmethod
    def karZararHesapla(self) -> float:
        """ Alış fiyatı ile güncel fiyat arasındaki yüzdelik değişimi verir. """
        pass
        
    @abstractmethod
    def toplamDegerGuncelle(self) -> float:
        """ Varlığın anlık toplam değerini (Miktar * Güncel Fiyat) verir. """
        pass

# 2. BASE CLASS (Soyut Sınıf)
class Varlik(IHesaplanabilir, ABC):
    def __init__(self, id: int, isim: str, sembol: str, miktar: float, alisFiyati: float, guncelDeger: float):
        self.id = id
        self.isim = isim
        self.sembol = sembol
        self.miktar = miktar
        self.alisFiyati = alisFiyati
        self.guncelDeger = guncelDeger

# 3. SUBCLASSES (Alt Sınıflar - Kalıtım)
class NakitVarlik(Varlik):
    def karZararHesapla(self) -> float:
        # Nakit için kar/zarar döviz kur farkından oluşur
        if self.alisFiyati == 0: return 0.0
        return ((self.guncelDeger - self.alisFiyati) / self.alisFiyati) * 100
        
    def toplamDegerGuncelle(self) -> float:
        return self.miktar * self.guncelDeger

class HisseSenedi(Varlik):
    def karZararHesapla(self) -> float:
        if self.alisFiyati == 0: return 0.0
        return ((self.guncelDeger - self.alisFiyati) / self.alisFiyati) * 100
        
    def toplamDegerGuncelle(self) -> float:
        return self.miktar * self.guncelDeger

class KriptoVarlik(Varlik):
    def karZararHesapla(self) -> float:
        if self.alisFiyati == 0: return 0.0
        return ((self.guncelDeger - self.alisFiyati) / self.alisFiyati) * 100
        
    def toplamDegerGuncelle(self) -> float:
        return self.miktar * self.guncelDeger

# 4. PORTFÖY YÖNETİMİ & RAPORLAMA (Kompozisyon)
class Portfoy:
    def __init__(self, cuzdan_id: int):
        self.cuzdan_id = cuzdan_id
        # Polymorphism: Farklı varlık tipleri (Nakit, Hisse, Kripto) aynı listede barınır
        self.varliklar: List[Varlik] = [] 
        
    def varlik_ekle(self, varlik: Varlik):
        self.varliklar.append(varlik)
        
    def portfoy_raporu_olustur(self) -> Dict[str, Any]:
        """ Toplam portföy dağılımını analiz eder ve JSON obje yapsında döner. """
        toplam_portfoy_degeri = sum(v.toplamDegerGuncelle() for v in self.varliklar)
        
        dagilim = {}
        varlik_detaylari = []
        
        for v in self.varliklar:
            deger = v.toplamDegerGuncelle()
            yuzde_katki = (deger / toplam_portfoy_degeri) * 100 if toplam_portfoy_degeri > 0 else 0
            
            # Dinamik olarak sınıf ismini (NakitVarlik, HisseSenedi vb.) alır:
            tip = type(v).__name__
            dagilim[tip] = dagilim.get(tip, 0) + yuzde_katki
            
            varlik_detaylari.append({
                "isim": v.isim,
                "sembol": v.sembol,
                "anlik_toplam_deger": round(deger, 2),
                "kar_zarar_yuzdesi": round(v.karZararHesapla(), 2)
            })
            
        return {
            "toplam_portfoy_degeri": round(toplam_portfoy_degeri, 2),
            "dagilim_ozeti": {k: f"%{round(v, 2)}" for k, v in dagilim.items()},
            "varliklar": varlik_detaylari
        }

# --- ÖRNEK KULLANIM ---
if __name__ == "__main__":
    benim_cuzdanim = Portfoy(cuzdan_id=1)
    
    # Yeni Varlıklar Oluşturuluyor (id, isim, sembol, miktar, alış_fiyatı, güncel_değer)
    dolar = NakitVarlik(1, "Amerikan Doları", "USD", 1000, 32.50, 34.00)
    thy = HisseSenedi(2, "Türk Hava Yolları", "THYAO", 50, 250.0, 305.5)
    btc = KriptoVarlik(3, "Bitcoin", "BTC", 0.05, 60000.0, 68500.0)
    
    # Varlıklar portföye ekleniyor
    benim_cuzdanim.varlik_ekle(dolar)
    benim_cuzdanim.varlik_ekle(thy)
    benim_cuzdanim.varlik_ekle(btc)
    
    # Çıktı Alınıyor
    import json
    print(json.dumps(benim_cuzdanim.portfoy_raporu_olustur(), indent=4, ensure_ascii=False))
