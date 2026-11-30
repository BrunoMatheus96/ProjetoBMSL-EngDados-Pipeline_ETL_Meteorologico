import pandas as pd
from pathlib import Path
import json
from src.utils.logging_config import get_logger
from src.config.settings import OUTPUT_RAW_PATH, OUTPUT_PROCESSED_PATH

logger = get_logger(__name__)

columns_names_to_rename = {
    "base": "base_medicao",
    "visibility": "visibilidade",
    "dt": "data_hora",
    "timezone": "fuso_horario_segundos",
    "id": "cidade_id",
    "name": "cidade_nome",
    "cod": "codigo_resposta",
    "coord.lon": "longitude",
    "coord.lat": "latitude",
    "main.temp": "temperatura",
    "main.feels_like": "sensacao_termica",
    "main.temp_min": "temperatura_min",
    "main.temp_max": "temperatura_max",
    "main.pressure": "pressao",
    "main.humidity": "umidade",
    "main.sea_level": "pressao_nivel_mar",
    "main.grnd_level": "pressao_nivel_solo",
    "wind.speed": "vento_velocidade",
    "wind.deg": "vento_direcao",
    "rain.1h": "chuva_1h",
    "snow.1h": "neve_1h",
    "wind.gust": "vento_rajada",
    "clouds.all": "nebulosidade",
    "sys.type": "sys_tipo",
    "sys.id": "sys_id",
    "sys.country": "pais",
    "sys.sunrise": "nascer_do_sol",
    "sys.sunset": "por_do_sol",
    # weather_id, weather_main, weather_description
}
columns_names_to_drop = ["weather", "clima_icone", "sys_tipo"]
columns_to_normalize_datetime = ["data_hora", "nascer_do_sol", "por_do_sol"]


# def create_dataframe(o que a função vai receber: o tipo) -> o que a função vai retornar:
def create_dataframe(path: Path = OUTPUT_RAW_PATH) -> pd.DataFrame:
    """
    Essa função de criar fica em transform porque ao criar o dataframe, se muda
    o formato do dado e decide quais campos ficam e como se chamam as colunas.
    Se os dados viessem em CSV ou em formato de tabelas ele até poderia estar em extract
    mas aqui o JSON é aninhado, e escolher campos e nomes de colunas é uma regra do seu pipeline.
    """

    logger.info("Criando DataFrame com base no arquivo JSON...")

    if not path.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {path}")

    # Essas duas linhas abrem um arquivo JSON e carregam o conteúdo dele em um dicionário Python (data)
    with open(path, encoding="utf-8") as f:
        data = json.load(f)

    df_raw = pd.json_normalize(data)
    logger.info("DataFrame criado com %s linha(s)", len(df_raw))
    return df_raw


def normalize_weather_columns(
    df_raw: pd.DataFrame,
    rename_map: dict[str, str],
    datetime_columns: list[str],
) -> pd.DataFrame:
    df_weather = pd.json_normalize(df_raw["weather"].apply(lambda x: x[0] if x else {}))

    df_weather = df_weather.rename(
        columns={
            "id": "clima_id",
            "main": "clima_principal",
            "description": "clima_descricao",
            "icon": "clima_icone",
        }
    )

    df_normalized = pd.concat([df_raw, df_weather], axis=1)
    logger.info(
        f"\n✓ Coluna 'weather' normalizada - {len(df_normalized.columns)} colunas"
    )

    logger.info(f"\n→ Renomeando {len(rename_map)} colunas...")
    df_normalized = df_normalized.rename(columns=rename_map)
    logger.info("✓ Colunas renomeadas")

    logger.info(f"\n→ Convertendo colunas para datetime: {datetime_columns}")

    for name in datetime_columns:
        df_normalized[name] = pd.to_datetime(
            df_normalized[name], unit="s", utc=True
        ).dt.tz_convert("America/Sao_Paulo")

    logger.info("✓ Colunas convertidas para datetime\n")

    return df_normalized


def drop_columns(df_normalized: pd.DataFrame, columns_names: list[str]) -> pd.DataFrame:
    """Remove as colunas que não serão usadas ou que já foram tratadas e repartidas."""

    logger.info(f"\n→ Removendo colunas: {columns_names}")

    df_droped = df_normalized.drop(columns=columns_names, errors="ignore")

    logger.info(f"✓ Colunas removidas - {len(df_droped.columns)} colunas restantes")

    return df_droped


def save_processed(
    df_transformed: pd.DataFrame, path: Path = OUTPUT_PROCESSED_PATH
) -> Path:
    """Salva o DataFrame transformado em data/processed no formato parquet."""

    path.parent.mkdir(parents=True, exist_ok=True)
    df_transformed.to_parquet(path, index=False)

    # Para CSV: df_transformed.to_csv(path, index=False, encoding="utf-8")
    logger.info("Arquivo processado salvo em %s", path)

    return path

def data_transformations() -> pd.DataFrame:
    print("\n Iniciando transformações")
    df_raw = create_dataframe()
    df_normalized = normalize_weather_columns(
        df_raw, columns_names_to_rename, columns_to_normalize_datetime
    )

    df_df_transformed = drop_columns(df_normalized, columns_names_to_drop)

    save_processed(df_df_transformed)

    logger.info("✓ Transformações concluídas\n")

    return df_df_transformed


if __name__ == "__main__":
    print(data_transformations().head().T)
