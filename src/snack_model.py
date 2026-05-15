from deep_translator import GoogleTranslator

class Snack:
    def __init__(self, raw_json):
        self.product_name = raw_json.get('product_name', 'Unknown')
        self.nutriments = raw_json.get('nutriments', {})
        self.sugar_100g = self.nutriments.get('sugars_100g', 0.0)
        
        # FIX: Extract the first language code found in the dictionary
        # If 'languages_codes' is {'fr': 'fr'}, this will grab 'fr'
        lang_codes = raw_json.get('languages_codes', {})
        self.lang = list(lang_codes.keys())[0] if lang_codes else 'en'
        
        self.clean_name = self._process_name()

    def _process_name(self):
        """Cleans and translates the snack name based on language code."""
        name = self.product_name.strip().lower()
        
        if name in ['', 'unknown', 'n/a']:
            return None
            
        try:
            # If the detected language is NOT English, translate it
            if self.lang != 'en':
                return GoogleTranslator(source='auto', target='en').translate(name)
        except Exception:
            pass 
            
        return name

    @property
    def is_valid(self):
        return self.clean_name is not None and self.sugar_100g > 0