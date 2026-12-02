from src.utils.logging_config import get_logger
from src.config.settings import DB_HOST, DATABASE, USER, PASSWORD, PORT
from urllib.parse import quote_plus
from sqlalchemy import create_engine
import pandas as pd

logger = get_logger(__name__)


def get_engine():
    logger.info(f"Conectando em {DB_HOST}:{PORT}/{DATABASE}")
    return create_engine(
        f"postgresql+psycopg2://{USER}:{quote_plus(PASSWORD)}@{DB_HOST}:{PORT}/{DATABASE}"
    )


engine = get_engine()


def load_weather_data(table_name: str, df):
    df.to_sql(
        name=table_name,
        con=engine,
        if_exists="append",
        index=False,
    )

    logger.info(f"✅ Dados carregados com sucesso!\n")

    df_check = pd.read_sql(f"SELECT * FROM {table_name}", con=engine)
    logger.info(f"Total de registros na tabela: {len(df_check)}\n")
