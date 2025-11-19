import unittest
from datetime import datetime, timedelta
import xml.etree.ElementTree as ET

from lib.entso_e.entso_e_data_parser import EntsoEDataParser

class TestEntsoEDataParser(unittest.TestCase):
    def setUp(self):
        self.xml_data = '''
        <Root>
            <Point>
                <position>1</position>
            </Point>
        </Root>
        '''

        self.parser = EntsoEDataParser(self.xml_data)
        self.start_time = datetime(2024, 1, 1, 0, 0)

    def make_point(self, position):
        point_xml = f'''
        <Point xmlns="urn:iec62325.351:tc57wg16:451-3:publicationdocument:7:3">
            <position>{position}</position>
        </Point>
        '''
        return ET.fromstring(point_xml)

    def test_point_to_time(self):
        # Position 1 should return start_time
        point1 = self.make_point(1)
        self.assertEqual(self.parser.point_to_time(point1, self.start_time), self.start_time)

        # Position 2 should return start_time + 15 minutes
        point2 = self.make_point(2)
        self.assertEqual(self.parser.point_to_time(point2, self.start_time), self.start_time + timedelta(minutes=15))

        # Position 5 should return start_time + 60 minutes
        point5 = self.make_point(5)
        self.assertEqual(self.parser.point_to_time(point5, self.start_time), self.start_time + timedelta(minutes=60))

if __name__ == '__main__':
    unittest.main()

