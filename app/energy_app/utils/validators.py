"""
Data validation utilities for building energy classification.
"""

from typing import Dict, Tuple, Optional, List
import math


class ValidationError(Exception):
    """Custom exception for validation errors."""
    pass


class BuildingDataValidator:
    """Validates building data before prediction."""
    
    # Field names
    REQUIRED_FIELDS = [
        'surface_area', 'wall_area', 'roof_area', 'glazing_area',
        'height', 'compactness', 'orientation'
    ]
    
    # Reasonable ranges for validation
    MIN_VALUES = {
        'surface_area': 1.0,
        'wall_area': 1.0,
        'roof_area': 1.0,
        'glazing_area': 0.0,
        'height': 0.1,
        'compactness': 0.01,
        'orientation': 0.0
    }
    
    MAX_VALUES = {
        'surface_area': 100000.0,
        'wall_area': 50000.0,
        'roof_area': 50000.0,
        'glazing_area': 10000.0,
        'height': 500.0,
        'compactness': 10.0,
        'orientation': 360.0
    }
    
    def __init__(self):
        """Initialize the validator."""
        pass
    
    def validate(self, data: Dict[str, any]) -> Tuple[bool, Optional[List[str]]]:
        """
        Validate building data.
        
        Args:
            data: Dictionary containing building data
        
        Returns:
            Tuple of (is_valid, list_of_errors)
        """
        errors = []
        
        # Check for required fields
        for field in self.REQUIRED_FIELDS:
            if field not in data:
                errors.append(f"Le champ '{field}' est requis")
                continue
            
            value = data[field]
            
            # Check if value is None or empty string
            if value is None or value == '':
                errors.append(f"Le champ '{field}' ne peut pas être vide")
                continue
            
            # Try to convert to float
            try:
                float_value = float(value)
            except (ValueError, TypeError):
                errors.append(f"Le champ '{field}' doit être un nombre")
                continue
            
            # Check for negative values (except glazing_area which can be 0)
            if float_value < 0:
                errors.append(f"Le champ '{field}' ne peut pas être négatif")
                continue
            
            # Check range
            min_val = self.MIN_VALUES.get(field, 0)
            max_val = self.MAX_VALUES.get(field, float('inf'))
            
            if float_value < min_val:
                errors.append(f"Le champ '{field}' doit être au moins {min_val}")
            elif float_value > max_val:
                errors.append(f"Le champ '{field}' doit être au plus {max_val}")
        
        # Additional logical validations
        if len(errors) == 0:
            logical_errors = self._validate_logical_consistency(data)
            errors.extend(logical_errors)
        
        return (len(errors) == 0, errors if errors else None)
    
    def _validate_logical_consistency(self, data: Dict[str, any]) -> List[str]:
        """
        Validate logical consistency between fields.
        
        Args:
            data: Dictionary containing building data
        
        Returns:
            List of error messages
        """
        errors = []
        
        try:
            surface_area = float(data.get('surface_area', 0))
            wall_area = float(data.get('wall_area', 0))
            roof_area = float(data.get('roof_area', 0))
            glazing_area = float(data.get('glazing_area', 0))
            height = float(data.get('height', 0))
            
            # Glazing area shouldn't exceed wall area significantly
            if glazing_area > wall_area * 1.2:
                errors.append("La surface vitrée ne peut pas dépasser significativement la surface des murs")
            
            # Wall area should be reasonable compared to surface area
            if height > 0 and surface_area > 0:
                estimated_wall_area = 4 * math.sqrt(surface_area) * height
                if wall_area > estimated_wall_area * 2:
                    errors.append("La surface des murs semble incohérente avec la surface au sol et la hauteur")
            
            # Roof area should be similar to surface area (for flat roofs)
            # or somewhat larger (for pitched roofs)
            if roof_area > surface_area * 3:
                errors.append("La surface du toit semble incohérente avec la surface au sol")
            
        except (ValueError, TypeError):
            # If conversion fails, skip logical checks
            pass
        
        return errors
    
    def normalize_data(self, data: Dict[str, any]) -> Dict[str, float]:
        """
        Convert and normalize input data to floats.
        
        Args:
            data: Dictionary containing building data
        
        Returns:
            Dictionary with float values
        
        Raises:
            ValidationError: If data cannot be normalized
        """
        normalized = {}
        
        for field in self.REQUIRED_FIELDS:
            if field not in data:
                raise ValidationError(f"Le champ '{field}' est requis")
            
            try:
                normalized[field] = float(data[field])
            except (ValueError, TypeError):
                raise ValidationError(f"Le champ '{field}' doit être un nombre")
        
        return normalized

