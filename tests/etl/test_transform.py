from src.etl.domain import Observation
from src.etl.extract import GhoRecord
from src.etl.transform import GhoTransformer


def test_maps_full_record():
    record: GhoRecord = {
        "IndicatorCode": "HIV_0000000026",
        "SpatialDim": "URY",
        "TimeDim": 2020,
        "Dim1": "Male",
        "NumericValue": 580.0,
        "Value": "580 [<500 - 660]",
        "Low": 500.0,
        "High": 660.0,
    }
    assert GhoTransformer().transform(record) == Observation(
        indicator_code="HIV_0000000026",
        country_code="URY",
        year=2020,
        dimension="Male",
        numeric_value=580.0,
        value_text="580 [<500 - 660]",
        low=500.0,
        high=660.0,
    )


def test_missing_numeric_value_is_none_and_dimension_defaults_to_empty():
    record: GhoRecord = {
        "IndicatorCode": "MALARIA_EST_CASES",
        "SpatialDim": "AGO",
        "TimeDim": 2019,
        "Dim1": None,
        "NumericValue": None,
        "Value": "No data",
    }
    observation = GhoTransformer().transform(record)
    assert observation is not None
    assert observation.numeric_value is None
    assert observation.dimension == ""


def test_skips_records_without_country_year_or_indicator():
    transformer = GhoTransformer()
    assert transformer.transform({"IndicatorCode": "X", "TimeDim": 2020}) is None
    assert transformer.transform({"IndicatorCode": "X", "SpatialDim": "ESP"}) is None
    assert transformer.transform({"SpatialDim": "ESP", "TimeDim": 2020}) is None
