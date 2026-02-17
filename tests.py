import unittest
import pandas as pd
import os
from main import convert_pdf_to_csv 

class TestMedsPdfParser(unittest.TestCase):
    
    def setUp(self):
        self.input_pdf = 'fixtures/input.pdf'
        self.expected_csv = 'fixtures/expected.csv'
        self.output_csv = 'fixtures/input_PROCESADO.csv' 

    def test_contenido_csv_es_exacto(self):
        convert_pdf_to_csv(self.input_pdf)

        df_result = pd.read_csv(self.output_csv, sep=';', encoding='utf-8-sig')
        df_expected = pd.read_csv(self.expected_csv, sep=';', encoding='utf-8-sig')

        pd.testing.assert_frame_equal(df_result, df_expected, check_dtype=False)

    def tearDown(self):
        if os.path.exists(self.output_csv):
            os.remove(self.output_csv)

if __name__ == '__main__':
    unittest.main()