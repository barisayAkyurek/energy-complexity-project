# experiments/measurement.py

import time
import os

import psutil
from codecarbon import EmissionsTracker

# pyJoules opsiyonel: AMD/Windows'ta çalışmayabilir, bu yüzden try/except ile yutuyoruz
try:
    # pyJoules importları (ortama göre değişebilir, burada iskelet bırakıyoruz)
    from pyJoules.energy_meter import EnergyMeter
    from pyJoules.device.rapl_device import RaplDevice
    from pyJoules.handler.pandas_handler import PandasHandler

    PYJOULES_AVAILABLE = True
except ImportError:
    PYJOULES_AVAILABLE = False


def measure_time(func, *args, **kwargs):

    start = time.perf_counter()
    result = func(*args, **kwargs)
    end = time.perf_counter()
    elapsed = end - start
    return elapsed, result


def measure_all(func, *args, **kwargs):
    
    process = psutil.Process(os.getpid())

    # Başlangıç sistem metrikleri
    cpu_percent_before = psutil.cpu_percent(interval=None)
    mem_info_before = process.memory_info()
    rss_before = mem_info_before.rss  # byte cinsinden fiziksel bellek

    io_before = None
    if hasattr(process, "io_counters"):
        io_before = process.io_counters()

    # CodeCarbon tracker
    tracker = EmissionsTracker(
        measure_power_secs=1,
        log_level="error",
        save_to_file=False
    )

    # pyJoules için placeholder
    cpu_energy_j = None
    dram_energy_j = None

    # CodeCarbon başlat
    tracker.start()

    # Zaman ölçümü başlangıcı
    t0 = time.perf_counter()

    # Asıl fonksiyonu çalıştır
    result = func(*args, **kwargs)

    # Zaman ölçümü bitişi
    t1 = time.perf_counter()

    # CodeCarbon durdur → kg CO2 eşdeğeri döner
    emissions_kg = tracker.stop()

    # Bitiş sistem metrikleri
    cpu_percent_after = psutil.cpu_percent(interval=None)
    mem_info_after = process.memory_info()
    rss_after = mem_info_after.rss

    io_after = None
    if hasattr(process, "io_counters"):
        io_after = process.io_counters()

    # Metrikleri bir sözlükte topluyoruz
    metrics = {
        "time_sec": t1 - t0,
        "cpu_percent_before": cpu_percent_before,
        "cpu_percent_after": cpu_percent_after,
        "rss_memory_before_bytes": rss_before,
        "rss_memory_after_bytes": rss_after,
        "emissions_kg_co2": emissions_kg,
        "cpu_energy_j": cpu_energy_j,
        "dram_energy_j": dram_energy_j
    }

    # I/O değişimi
    if io_before is not None and io_after is not None:
        metrics["io_read_bytes_delta"] = io_after.read_bytes - io_before.read_bytes
        metrics["io_write_bytes_delta"] = io_after.write_bytes - io_before.write_bytes

    return metrics, result
