import json
import logging

import requests

from src.config.settings import OUTPUT_RAW_PATH
from src.connectors.api_get_weather import get_weather
from utils.logging_config import get_logger

logger = get_logger(__name__)

# def extract_weather_data(o que a função vai receber: o tipo) -> o que a função vai retornar:
def extract_weather_data(city: str = "Sao Paulo,BR") -> dict:
    try:
        data = get_weather(city)
    except requests.RequestException as e:
        logger.error("Erro na requisição: %s", type(e).__name__)
        return {}

    if not data:
        logger.warning("Nenhum dado retornado")
        return {}

    OUTPUT_RAW_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT_RAW_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

    logger.info("Arquivo salvo em %s", OUTPUT_RAW_PATH)
    return data