import pytest
from src.snack_model import Snack

def test_snack_extraction():
    """
    Test 1: Check if the class correctly extracts name and sugar 
    from a piece of mock JSON data.
    """
    # Mock dictionary
    mock_data = {
        "product_name": "Mars Bar",
        "nutriments": {"sugars_100g": 50.5},
        "languages_codes": {"en": "en"}
    }
    
    # Create the Snack object
    snack = Snack(mock_data)
    
    # Assert (Verify) that the values are what we expect
    assert snack.clean_name == "mars bar"
    assert snack.sugar_100g == 50.5
    assert snack.is_valid is True

def test_invalid_snack():
    """
    Test 2: Make sure the class correctly rejects 'bad' snacks 
    (like those missing a name or sugar data).
    """
    bad_data = {
        "product_name": "Unknown",
        "nutriments": {},
    }
    
    snack = Snack(bad_data)
    
    # This should be invalid because we don't want to analyze 'Unknown' items
    assert snack.is_valid is False

def test_translation_logic():
    """
    Test 3: Verify the 'deep-translator' logic works for non-English names.
    """
    non_english_data = {
        "product_name": "Chocolat Noir",
        "nutriments": {"sugars_100g": 24.0},
        "languages_codes": {"fr": "fr"}
    }
    
    snack = Snack(non_english_data)
    
    # Even though we gave it French, our model should normalize it to English
    assert snack.clean_name == "dark chocolate"