from __future__ import annotations

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    edge_name: str = "smartfarm-edge-01"

    sqlite_path: str = "./data/edge.sqlite3"
    images_dir: str = "./data/images"

    api_host: str = "0.0.0.0"
    api_port: int = 8000

    sample_interval_seconds: int = 10
    image_interval_seconds: int = 30

    enable_real_dht: bool = False
    enable_real_sht31: bool = False
    enable_real_moisture: bool = False
    enable_real_camera: bool = False

    dht_type: str = "DHT11"  # DHT11 or DHT22
    dht_pin: str = "D4"  # GPIO4 (BCM)

    sht31_i2c_address: str = "0x44"

    ads1115_i2c_address: str = "0x48"
    ads1115_channel: int = 0

    sim_ph_baseline: float = 6.8
    sim_npk_baseline: float = 0.6
    sim_air_temp_c_baseline: float = 24.0
    sim_air_humidity_pct_baseline: float = 55.0
    sim_soil_moisture_baseline: float = 0.55


settings = Settings()

