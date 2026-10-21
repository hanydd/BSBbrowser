# SPDX-License-Identifier: AGPL-3.0-or-later
from pathlib import Path
import unittest
from generate_reporting_views import render_reporting_views


class ReportingCategoryTests(unittest.TestCase):
    def test_generated_view_is_up_to_date(self):
        self.assertEqual(Path(__file__).with_name('reporting_views.sql').read_text(), render_reporting_views())

    def test_view_counts_jumpscares_and_preserves_leaderboard_visibility(self):
        sql = render_reporting_views()
        self.assertIn("category = 'jumpscare'", sql)
        self.assertIn('COALESCE(sponsor."categorySumJumpscare", 0)', sql)
        self.assertIn('"shadowHidden" <> 1', sql)
        self.assertIn('"shadowBannedUsers"."userID" IS NULL', sql)
        self.assertNotIn('{{', sql)
