from enum import Enum


class Column(Enum):
    """Column definitions with normalized keys and display names."""
    PACIENTE = ('paciente', 'Paciente')
    ACCION = ('accion', 'Acción')
    DESDE_HASTA = ('desde', 'Desde/Hasta')
    MEDICACION = ('medicacion', 'Medicación')
    VIA = ('via', 'Vía')
    DETALLE_DOSIS = ('detalle_dosis', 'Detalle_Dosis')
    ADE = ('ade', 'aDe')
    DE = ('de', 'De')
    CO = ('co', 'Co')
    ME = ('me', 'Me')
    CE = ('ce', 'Ce')
    NO = ('no', 'No')
    OTROS = ('otros', 'Otros')
    
    def __init__(self, key, display_name):
        self.key = key
        self.display_name = display_name
    
    @classmethod
    def get_mapping(cls):
        """Get dictionary mapping keys to display names."""
        return {col.key: col.display_name for col in cls}
    
    @classmethod
    def get_display_names(cls):
        """Get list of display names."""
        return [col.display_name for col in cls]
