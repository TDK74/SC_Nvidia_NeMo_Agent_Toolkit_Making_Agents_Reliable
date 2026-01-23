import os
import sys
import pandas as pd

from climate_tools_simple import (calculate_statistics, create_visualization,
                                  filter_by_country, find_extreme_years,
                                  list_countries, load_climate_data)
from dotenv import load_dotenv
from IPython.display import Image
from nat.builder.builder import Builder
from nat.builder.function_info import FunctionInfo
from nat.cli.register_workflow import register_function
from nat.data_models.function import FunctionBaseConfig
from pydantic import BaseModel, Field


sys.path.append('standalone_tools')
load_dotenv()

print("API key set:", "Yes" if os.getenv('NVIDIA_API_KEY') else "No")

## ------------------------------------------------------ ##
df = load_climate_data("../resources/climate_data/temperature_annual.csv")
print(f"Loaded {len(df)} temperature records")
print(f"Years covered: {df['year'].min()}-{df['year'].max()}")
print(f"Countries: {df['country_name'].nunique()}")

## ------------------------------------------------------ ##
print(calculate_statistics.__doc__)

## ------------------------------------------------------ ##
global_stats = calculate_statistics(df)
print("Global temperature statistics: ")
print(global_stats)

## ------------------------------------------------------ ##
print(create_visualization.__doc__)

## ------------------------------------------------------ ##
result = create_visualization(df, plot_type = "annual_trend", save_path = "global_trend.png")
print(result)

## ------------------------------------------------------ ##
Image("global_trend.png")

## ------------------------------------------------------ ##
class CalculateStateInput(BaseModel):
    country: str = Field(default = "",
                        description = ("Country name to filter by (e.g. 'United States', 'France')."
                                       "Leave empty for global statistics.")
                        )

## ------------------------------------------------------ ##
class CalculateStatisticsConfig(FunctionBaseConfig, name = "simple_calculate_statistics"):
    pass

## ------------------------------------------------------ ##
@register_function(config_type = CalculateStatisticsConfig)
async def calculate_statistics_tool(config: CalculateStatisticsConfig, builder: Builder):
    df = load_climate_data(DATA_PATH)

    async def _wrapper(country: str = "") -> str:
        country_param = None if country == "" else country
        result = calculate_statistics(df, country_param)

        return result

    yield FunctionInfo.from_fn(_wrapper, input_schema = CalculateStatsInput,
                                description = ("Calculate temperature statistics globally or for a "
                                                "specific country."
                                                "Returns JSON with: mean_temperature (°C), "
                                                "min_temperature (°C), max_temperature (°C), "
                                                "std_deviation (°C), num_records (count), "
                                                "trend_per_decade (°C/decade), years_analyzed "
                                                "(e.g. '1950-2025'), and country (if specified).")
                            )

## ------------------------------------------------------ ##
Image("climate_plot.png")
