import numpy as np
import matplotlib.pyplot as plt

def denaturation_rate(T_Celsius, E_a_kJmol, A):
    """
    Denatürasyon hızını hesaplayan fonksiyon.
    
    Parameters:
    T_Celsius (float): Sıcaklık (°C)
    E_a_kJmol (float): Aktivasyon enerjisi (kJ/mol)
    A (float): Frekans faktörü (1/s)
    
    Returns:
    k (float): Denatürasyon hızı (1/s)
    """
    
    # Sıcaklık (Kelvin) dönüşümü
    T_Kelvin = T_Celsius + 273.15
    
    # Gaz sabiti (J/mol·K)
    R = 8.314
    
    # Arrhenius Denklemi ile denatürasyon hızının hesaplanması
    k = A * np.exp(-E_a_kJmol * 1000 / (R * T_Kelvin))  # E_a kJ/mol olduğu için 1000 ile çarpıyoruz
    return k

def denatured_amount(k, t, N0):
    """
    Denatürasyona uğrayan DNA miktarını hesaplayan fonksiyon.
    
    Parameters:
    k (float): Denatürasyon hızı (1/s)
    t (float): Zaman (saniye)
    N0 (float): Başlangıçtaki DNA miktarı (örneğin 1)
    
    Returns:
    N_t (float): Zaman sonunda denatüre olmuş DNA miktarı
    """
    N_t = N0 * np.exp(-k * t)
    return N_t

# Test parametreleri (literatürden alınmış değerler)
E_a_kJmol = 70  # Aktivasyon enerjisi 70 kJ/mol
A = 1e6         # Frekans faktörü 1e6 1/s
T_Celsius = 95  # Denatürasyon sıcaklığı 95°C
N0 = 1

# Zaman parametreleri
t_values = np.linspace(0, 60, 100)

# Denatürasyon hızını hesapla
denat_rate = denaturation_rate(T_Celsius, E_a_kJmol, A)

# Zaman içinde denatüre olan DNA miktarını hesapla
denat_amount = denatured_amount(denat_rate, t_values, N0)

# Sonuçları grafik olarak göster
plt.plot(t_values, denat_amount)
plt.title(f"Denatürasyon: {T_Celsius}°C, E_a={E_a_kJmol} kJ/mol")
plt.xlabel("Zaman (saniye)")
plt.ylabel("Denatüre olmuş DNA miktarı")
plt.grid(True)
plt.show()


print(f"Denatürasyon hızı (k): {denat_rate:.2e} 1/s")
