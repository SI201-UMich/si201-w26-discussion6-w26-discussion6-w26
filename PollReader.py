import os
import unittest

class PollReader():
    """
    A class for reading and analyzing polling data.
    """

    def __init__(self, filename):
        """
        The constructor. Opens up the specified file, reads in the data,
        closes the file handler, and sets up the data dictionary that will be
        populated with build_data_dict().

        DO NOT CHANGE THIS METHOD.
        """
        self.base_path = os.path.abspath(os.path.dirname(__file__))
        self.full_path = os.path.join(self.base_path, filename)

        with open(self.full_path, 'r') as file_obj:
            self.raw_data = file_obj.readlines()

        self.data_dict = {
            'month': [],
            'date': [],
            'sample': [],
            'sample type': [],
            'Harris result': [],
            'Trump result': []
        }

    ####################################################################
    ##### TASK 1
    ##### There is ONE bug in this method! Be sure to fix it!
    ####################################################################
    def build_data_dict(self):
        """
        Reads the raw data from the CSV and builds a dictionary where
        each key is the name of a column, and each value is a list
        containing the data for each row under that column heading.
        """

        # Skip the header row
        for row in self.raw_data[1:]:
            # Split the row by comma
            separated = row.strip().split(' ')
            
            # Map each part of the row to the correct column
            self.data_dict['month'].append(separated[0])
            self.data_dict['date'].append(int(separated[1]))
            self.data_dict['sample'].append(int(separated[2].split(" ")[0]))
            self.data_dict['sample type'].append(separated[2].split(" ")[1])
            self.data_dict['Harris result'].append(float(separated[3]))
            self.data_dict['Trump result'].append(float(separated[4]))

    ####################################################################
    ##### TASK 2
    ##### Read the instructions below to implement the function.
    ####################################################################
    def highest_polling_candidate(self):
        """
        Finds the highest polling candidate out of all the polling dates 
        and their polling percentage.

        1. Iterate through the Harris result column.
        2. Iterate through the Trump result column.
        3. Return a TUPLE with the name of the candidate and the polling percentage
        4. If equal, return EVEN instead of the candidate name

        Returns:
            tuple: A tuple with the name of the candidate and their polling percentage
                Example: (Harris, 0.51)
                Example: (EVEN, 0.51)
        """
        pass

    ####################################################################
    ##### TASK 3
    ##### Read the instructions below to implement the function.
    ####################################################################
    def likely_voter_polling_average(self):
        """
        Calculate the average polling percentage for each candidate among likely voters only.

        Returns:
            tuple: A tuple containing the average polling percentages for Harris and Trump
                   among likely voters, in that order.
                Example: (0.4456, 0.4678)
        """
        pass

    ####################################################################
    ##### TASK 4
    ##### Read the instructions below to implement the function.
    ####################################################################
    def polling_history_change(self):
        """
        Calculates the average result for each candidate in the earliest 30 polls
        and the latest 30 polls, then returns the net change between those averages.

        Returns:
            tuple: A tuple containing the net change for Harris and Trump, in that order.
                Example: (0.0124, 0.0231)
        """
        pass

####################################################################
##### DO NOT CHANGE THE UNIT TEST CODE BELOW!
####################################################################

class TestPollReader(unittest.TestCase):
    """
    Test cases for the PollReader class.
    """
    def setUp(self):
        # Create a PollReader object using the polling_data CSV file
        self.poll_reader = PollReader('polling_data.csv')
        self.poll_reader.build_data_dict()

    def test_build_data_dict(self):
        self.assertEqual(len(self.poll_reader.data_dict['date']), len(self.poll_reader.data_dict['sample']))
        self.assertTrue(all(isinstance(x, int) for x in self.poll_reader.data_dict['date']))
        self.assertTrue(all(isinstance(x, int) for x in self.poll_reader.data_dict['sample']))
        self.assertTrue(all(isinstance(x, str) for x in self.poll_reader.data_dict['sample type']))
        self.assertTrue(all(isinstance(x, float) for x in self.poll_reader.data_dict['Harris result']))
        self.assertTrue(all(isinstance(x, float) for x in self.poll_reader.data_dict['Trump result']))

    def test_highest_polling_candidate(self):
        candidate, percentage = self.poll_reader.highest_polling_candidate()
        self.assertEqual(candidate, "Harris")
        self.assertAlmostEqual(percentage, 0.57)

    def test_likely_voter_polling_average(self):
        harris_avg, trump_avg = self.poll_reader.likely_voter_polling_average()
        self.assertAlmostEqual(harris_avg, 0.4934)
        self.assertAlmostEqual(trump_avg, 0.4604)

    def test_polling_history_change(self):
        harris_change, trump_change = self.poll_reader.polling_history_change()
        self.assertAlmostEqual(harris_change, 0.0153)
        self.assertAlmostEqual(trump_change, 0.0207)

if __name__ == '__main__':
    unittest.main(verbosity=2)