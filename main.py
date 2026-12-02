from src.load_data_api import load_weather_data
from src.extract_data_api import extract_weather_data
from src.transform_data_api import data_transformations
from src.utils.logging_config import get_logger

import traceback


def main():
    logger = get_logger(__name__)

    try:
        logger.info("ETAPA 1: EXTRACT")
        extract_weather_data(city="Sao Paulo,BR")

        logger.info("ETAPA 2: TRANSFORM")
        df = data_transformations()

        logger.info("ETAPA 3: LOAD")
        load_weather_data(table_name="sp_weather", df=df)

        print("✅ Pipeline concluído com sucesso!")

    except Exception as e:
        logger.error(f"❌ ERRO no Pipeline: {e}")
        traceback.print_exc()


if __name__ == "__main__":
    main()
